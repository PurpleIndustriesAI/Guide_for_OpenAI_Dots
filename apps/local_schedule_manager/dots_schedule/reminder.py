"""GUIDE-EXTERNAL-REMINDER-SKELETON-A1. Astra, exact served model unavailable.
Local simulation only; no network or external sender.
"""
import hashlib
import json
from .store import LocalSchedule, EVENT_ID, TASK_ID, event_id, epoch

def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")

def digest(value):
    return hashlib.sha256(value).hexdigest()

def _row(store, ident):
    return store.db.execute("""SELECT e.*,t.prompt,t.state AS task_state FROM main.events e
        JOIN main.tasks t ON e.task_id=t.id WHERE e.id=?""",(ident,)).fetchone()

def _receipt(row):
    if (row["id"] != event_id(row["task_id"],row["due"]) or
        type(row["attempt"]) is not int or row["attempt"]!=1 or
        epoch(row["reviewed_at"]) < epoch(row["due"]) or row["review_started_at"]!=row["reviewed_at"]):
        raise ValueError("invalid simulation custody")
    payload={"schema":1,"mode":"local_simulation_only","external_delivery":False,
             "event_id":row["id"],"task_id":row["task_id"],"due_utc_seconds":row["due"],
             "attempt":row["attempt"],"recorded_utc_seconds":row["reviewed_at"],
             "message_sha256":digest(row["prompt"].encode("utf-8"))}
    return {**payload,"receipt_sha256":digest(canonical(payload))}

def simulate_reminder(store, ident, now):
    """Atomically consume one local card; no external delivery."""
    if type(store) is not LocalSchedule or type(ident) is not str or not EVENT_ID.fullmatch(ident):
        raise ValueError("invalid simulation identity")
    now=epoch(now)
    with store.tx():
        row=_row(store,ident)
        if row is None:
            return {"state":"held","external_delivery":False}
        if row["state"]=="reviewed_local":
            try: receipt=_receipt(row)
            except (ValueError,TypeError,UnicodeError): return {"state":"held","external_delivery":False}
            if row["receipt"]!=receipt["receipt_sha256"]:
                return {"state":"held","external_delivery":False}
            return {"state":"already_simulated","receipt":receipt,"external_delivery":False}
        if (row["state"]!="pending" or row["task_state"]!="active" or row["due"]>now or
            row["attempt"]!=0 or row["receipt"] is not None or row["review_started_at"] is not None or
            row["reviewed_at"] is not None or row["id"]!=event_id(row["task_id"],row["due"])):
            return {"state":"held","external_delivery":False}
        expected=dict(row)
        expected.update(attempt=1,state="reviewed_local",review_started_at=now,reviewed_at=now)
        receipt=_receipt(expected)
        expected["receipt"]=receipt["receipt_sha256"]
        n=store.db.execute("""UPDATE main.events SET state='reviewed_local',attempt=1,receipt=?,
            review_started_at=?,reviewed_at=? WHERE id=? AND state='pending' AND attempt=0""",
            (expected["receipt"],now,now,ident)).rowcount
        after=_row(store,ident)
        if n!=1 or after is None or dict(after)!=expected:
            raise ValueError("simulation write readback mismatch")
    after=_row(store,ident)
    if after is None or any(after[k]!=expected[k] for k in expected if k!="task_state"):
        return {"state":"held","external_delivery":False}
    return {"state":"simulated","receipt":receipt,"external_delivery":False}

def simulate_task(store, task, now, limit=128):
    """Consume due cards only for the selected task."""
    if type(store) is not LocalSchedule or type(task) is not str or not TASK_ID.fullmatch(task):
        raise ValueError("invalid task identity")
    now=epoch(now)
    if type(limit) is not int or not 1<=limit<=128:raise ValueError("invalid batch limit")
    rows=store.db.execute("""SELECT id FROM main.events WHERE task_id=? AND state='pending'
           AND due<=? ORDER BY due,id LIMIT ?""",(task,now,limit)).fetchall()
    return {"task_id":task,"results":[simulate_reminder(store,row[0],now) for row in rows],"external_delivery":False}
