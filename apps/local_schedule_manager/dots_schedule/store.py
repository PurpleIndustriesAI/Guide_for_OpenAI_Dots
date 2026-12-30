"""Astra source author; deterministic, local-only schedule and receipt custody."""
from __future__ import annotations
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import hashlib
import json
import os
import re
import sqlite3
import stat
import uuid

UTC = timezone.utc
UTC_EPOCH = datetime(1970,1,1,tzinfo=UTC)
LIMIT = 128
MAX_TEXT = 16_384
MAX_INTERVAL_MINUTES = 525_600
TIME_MAX = 253402300799  # 9999-12-31T23:59:59Z
TIME_MIN = 0
APP_ID = 0x53434844
DB_VERSION = 1
TASK_ID = re.compile(r"[0-9a-f]{32}\Z")
EVENT_ID = re.compile(r"[0-9a-f]{64}\Z")

def epoch(value: int) -> int:
    if type(value) is not int or not TIME_MIN <= value <= TIME_MAX:
        raise ValueError("invalid UTC seconds")
    return value

def local_to_utc(local: str, zone: str, fold: int | None = None) -> int:
    """Resolve exact local wall time. Reject gap; require an explicit choice in ambiguous folds."""
    if type(local) is not str or not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(?::\d{2})?", local):
        raise ValueError("use YYYY-MM-DDTHH:MM[:SS]")
    if type(zone) is not str or not zone or len(zone) > 128 or (fold is not None and (type(fold) is not int or fold not in (0, 1))):
        raise ValueError("invalid timezone/fold")
    try:
        local_dt = datetime.fromisoformat(local)
        tz = ZoneInfo(zone)
    except (ValueError, ZoneInfoNotFoundError, OverflowError, OSError) as e:
        raise ValueError("invalid local time or unavailable IANA timezone") from e
    choices = {}
    for f in (0,1):
        try:
            z = local_dt.replace(tzinfo=tz, fold=f)
            utc = z.astimezone(UTC)
            back = utc.astimezone(tz)
            if back.replace(tzinfo=None)==local_dt and back.fold==f:
                delta = utc - UTC_EPOCH
                choices[f]=epoch(delta.days*86400 + delta.seconds)
        except (OverflowError, OSError) as e:
            raise ValueError("local time outside supported UTC range") from e
    if not choices:
        raise ValueError("nonexistent local time")
    if len(choices)>1 and fold is None:
        raise ValueError("ambiguous local time; choose fold 0 or 1")
    if fold is not None and fold not in choices:
        raise ValueError("invalid fold for local time")
    return choices[fold] if fold is not None else next(iter(choices.values()))

def instant(t: int) -> str:
    return (UTC_EPOCH + timedelta(seconds=epoch(t))).isoformat().replace("+00:00","Z")

def interval_advance(t: int, minutes: int | None) -> int | None:
    if minutes is None: return None
    nxt=t+minutes*60
    return nxt if nxt<=TIME_MAX else None

def event_id(task: str, due: int) -> str:
    if type(task) is not str or not TASK_ID.fullmatch(task): raise ValueError("invalid task ID")
    return hashlib.sha256(f"local-schedule-v1:{task}:{epoch(due)}".encode("ascii")).hexdigest()

def text_value(value: str, maximum: int, name: str) -> str:
    if type(value) is not str or not value.strip() or len(value)>maximum or "\x00" in value:
        raise ValueError(f"invalid {name}")
    return value

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE IF NOT EXISTS tasks(
 id TEXT PRIMARY KEY, title TEXT NOT NULL, prompt TEXT NOT NULL, tz TEXT NOT NULL,
 first_due INTEGER NOT NULL, interval_minutes INTEGER, next_due INTEGER,
 state TEXT NOT NULL CHECK(state IN ('active','paused','expired_paused','cancelled'))
);
CREATE TABLE IF NOT EXISTS events(
 id TEXT PRIMARY KEY, task_id TEXT NOT NULL REFERENCES tasks(id), due INTEGER NOT NULL,
 state TEXT NOT NULL CHECK(state IN ('pending','reviewing','reviewed_local','uncertain','cancelled')),
 attempt INTEGER NOT NULL DEFAULT 0 CHECK(attempt>=0), receipt TEXT UNIQUE,
 review_started_at INTEGER, reviewed_at INTEGER, UNIQUE(task_id,due),
 CHECK((state='reviewed_local' AND receipt IS NOT NULL AND reviewed_at IS NOT NULL)
 OR (state<>'reviewed_local' AND receipt IS NULL AND reviewed_at IS NULL))
);
CREATE INDEX IF NOT EXISTS due_idx ON tasks(state,next_due);
CREATE INDEX IF NOT EXISTS event_idx ON events(state,due);
"""

class LocalSchedule:
    """Owner-selected local database. No external execution, no notification and no background daemon."""
    def __init__(self, path: Path):
        path=Path(path)
        if not path.parent.is_dir() or path.parent.is_symlink(): raise ValueError("choose an existing private directory")
        par=path.parent.stat()
        if os.name=="posix" and (par.st_uid!=os.getuid() or par.st_mode&0o077): raise ValueError("choose an owner-only directory")
        created=False
        if path.exists() or path.is_symlink():
            st=path.lstat()
            if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1: raise ValueError("not a private regular database")
            if os.name=="posix" and (st.st_uid!=os.getuid() or st.st_mode&0o077): raise ValueError("database must be owner-only")
        else:
            fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,"O_NOFOLLOW",0),0o600)
            os.close(fd);created=True
        self.db=sqlite3.connect(path,timeout=5,isolation_level=None)
        self.db.row_factory=sqlite3.Row
        try:
            if created:
                self.db.executescript(f"BEGIN IMMEDIATE; PRAGMA application_id={APP_ID}; PRAGMA user_version={DB_VERSION};"+SCHEMA+"COMMIT;")
            elif (self.db.execute("PRAGMA application_id").fetchone()[0]!=APP_ID or
                  self.db.execute("PRAGMA user_version").fetchone()[0]!=DB_VERSION):
                raise ValueError("not a recognized local schedule database; select a fresh file")
            self.db.execute("PRAGMA foreign_keys=ON")
            self.db.execute("PRAGMA synchronous=FULL")
        except BaseException:
            self.db.close();raise
    def close(self): self.db.close()
    @contextmanager
    def tx(self):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            yield
            self.db.execute("COMMIT")
        except BaseException:
            self.db.execute("ROLLBACK")
            raise
    def create(self,title,prompt,local,zone,fold=None,every_minutes=None):
        title=text_value(title,120,"title");prompt=text_value(prompt,MAX_TEXT,"task")
        due=local_to_utc(local,zone,fold)
        if every_minutes is not None and (type(every_minutes) is not int or not 1<=every_minutes<=MAX_INTERVAL_MINUTES):
            raise ValueError("invalid fixed UTC interval")
        ident=uuid.uuid4().hex
        with self.tx():
            self.db.execute("INSERT INTO tasks VALUES(?,?,?,?,?,?,?,'active')",(ident,title,prompt,zone,due,every_minutes,due))
        return ident
    def tasks(self):
        """Metadata view deliberately excludes the locally stored authored prompt."""
        return [dict(x) for x in self.db.execute("SELECT id,title,tz,first_due,interval_minutes,next_due,state FROM tasks ORDER BY id")]
    def plan(self,task):
        """Explicit local-owner viewing of an authored task, not a provider request."""
        row=self.db.execute("SELECT * FROM tasks WHERE id=?",(task,)).fetchone()
        if row is None: raise ValueError("task not found")
        return dict(row)
    def provider_plan(self,task,now):
        """Review-ready local draft, no registration, no asserted quota or eligibility."""
        row=self.plan(task)
        if row["state"]!="active" or row["next_due"] is None or row["next_due"]<=epoch(now):
            raise ValueError("no future active occurrence to prepare")
        start=(UTC_EPOCH + timedelta(seconds=epoch(row["next_due"]))).strftime("%Y%m%dT%H%M%SZ")
        lines=["BEGIN:VEVENT",f"DTSTART:{start}"]
        if row["interval_minutes"] is not None:
            lines.append(f"RRULE:FREQ=MINUTELY;INTERVAL={row['interval_minutes']}")
        lines.append("END:VEVENT")
        return {"state":"local_draft_only","title":row["title"],"owner_task_text":row["prompt"],
                "schedule_proposal":"\r\n".join(lines)+"\r\n",
                "timezone_display":row["tz"],"next_utc":instant(row["next_due"]),
                "eligibility":"provider must verify; no registration or guarantee",
                "external_delivery":False}
    def events(self):
        return [dict(x) for x in self.db.execute("SELECT * FROM events ORDER BY due,id")]
    def poll(self,now,limit=LIMIT):
        """Materialize due local review cards only; bounded, idempotent, no external effects."""
        now=epoch(now)
        if type(limit) is not int or not 1<=limit<=LIMIT:raise ValueError("invalid batch limit")
        out=[]
        with self.tx():
            for _ in range(limit):
                row=self.db.execute("SELECT id,next_due,interval_minutes FROM tasks WHERE state='active' AND next_due<=? ORDER BY next_due,id LIMIT 1",(now,)).fetchone()
                if row is None: break
                ident=event_id(row["id"],row["next_due"])
                self.db.execute("INSERT INTO events(id,task_id,due,state) VALUES(?,?,?,'pending')",(ident,row["id"],row["next_due"]))
                self.db.execute("UPDATE tasks SET next_due=? WHERE id=?",(interval_advance(row["next_due"],row["interval_minutes"]),row["id"]))
                out.append(ident)
        return out
    def backlog(self,now):
        return self.db.execute("SELECT COUNT(*) FROM tasks WHERE state='active' AND next_due<=?",(epoch(now),)).fetchone()[0]
    def pause(self,task):
        with self.tx():
            n=self.db.execute("UPDATE tasks SET state='paused' WHERE id=? AND state='active'",(task,)).rowcount
            if n:self._withdraw(task)
        return bool(n)
    def _withdraw(self,task):
        self.db.execute("UPDATE events SET state='cancelled' WHERE task_id=? AND state='pending'",(task,))
        self.db.execute("UPDATE events SET state='uncertain' WHERE task_id=? AND state='reviewing'",(task,))
    def resume(self,task,now):
        now=epoch(now)
        with self.tx():
            row=self.db.execute("SELECT next_due,interval_minutes FROM tasks WHERE id=? AND state='paused'",(task,)).fetchone()
            if row is None:return False
            nxt,minutes=row
            if nxt is not None and nxt<=now:
                if minutes is None:nxt=None
                else:
                    step=minutes*60;nxt=nxt+((now-nxt)//step+1)*step
                    if nxt>TIME_MAX:nxt=None
            state="active" if nxt is not None else "expired_paused"
            self.db.execute("UPDATE tasks SET state=?,next_due=? WHERE id=?",(state,nxt,task))
        return True
    def cancel(self,task):
        with self.tx():
            n=self.db.execute("UPDATE tasks SET state='cancelled',next_due=NULL WHERE id=? AND state<>'cancelled'",(task,)).rowcount
            if n:self._withdraw(task)
        return bool(n)
    def begin_local_review(self,ident,now):
        """One durable local acknowledgement claim; never a remote delivery grant."""
        now=epoch(now)
        with self.tx():
            row=self.db.execute("""UPDATE events SET state='reviewing',attempt=attempt+1,review_started_at=?
              WHERE id=? AND state='pending' AND due<=? AND task_id IN(SELECT id FROM tasks WHERE state='active')
              RETURNING attempt""",(now,ident,now)).fetchone()
        return row[0] if row else None
    def finish_local_review(self,ident,attempt,now):
        """Record the owner's local acknowledgement only; no claim the scheduled task ran."""
        now=epoch(now)
        if type(ident) is not str or not EVENT_ID.fullmatch(ident) or type(attempt) is not int or attempt<1:raise ValueError("invalid review identity")
        receipt=hashlib.sha256(json.dumps(["local_review_only",ident,attempt,now],separators=(",",":")).encode()).hexdigest()
        with self.tx():
            row=self.db.execute("""UPDATE events SET state='reviewed_local',receipt=?,reviewed_at=?
              WHERE id=? AND attempt=? AND state='reviewing' AND review_started_at<=? AND task_id IN(SELECT id FROM tasks WHERE state='active')
              RETURNING receipt""",(receipt,now,ident,attempt,now)).fetchone()
        return row[0] if row else None
    def recover_uncertain(self,ident,attempt):
        """Explicitly recover interrupted local review. No inferred completion or retry."""
        if type(attempt) is not int or attempt<1:raise ValueError("invalid attempt")
        with self.tx():
            n=self.db.execute("UPDATE events SET state='uncertain' WHERE id=? AND attempt=? AND state='reviewing'",(ident,attempt)).rowcount
        return bool(n)

def provider_status():
    return {"provider":"official_chatgpt_scheduled_tasks","connected":False,
            "execution":"unavailable_in_this_local_app",
            "local_receipts":"local_review_only","external_delivery":False}
