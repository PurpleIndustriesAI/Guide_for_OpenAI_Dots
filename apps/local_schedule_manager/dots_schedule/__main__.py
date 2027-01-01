"""Astra: standalone local CLI; no automatic prompt submission."""
import argparse
from pathlib import Path
import json
import time
from .store import LocalSchedule, provider_status, instant
from .reminder import simulate_reminder, simulate_task

def main():
    p=argparse.ArgumentParser(description="Local schedule manager. No external execution.")
    p.add_argument("--db",type=Path,required=True)
    sub=p.add_subparsers(dest="op",required=True)
    c=sub.add_parser("create");c.add_argument("--title",required=True);c.add_argument("--prompt-file",type=Path,required=True);c.add_argument("--local-time",required=True);c.add_argument("--timezone",required=True);c.add_argument("--fold",type=int,choices=(0,1));c.add_argument("--every-minutes",type=int)
    for name in ("list","poll","events","provider","gui"):sub.add_parser(name)
    for name in ("pause","resume","cancel","show-local-plan","prepare-provider-plan"):
        q=sub.add_parser(name);q.add_argument("task")
    for name in ("review","recover"):
        q=sub.add_parser(name);q.add_argument("event")
        if name=="recover":q.add_argument("attempt",type=int)
    q=sub.add_parser("simulate-reminder");q.add_argument("event")
    q=sub.add_parser("simulate-task");q.add_argument("task")
    a=p.parse_args()
    if a.op=="provider":
        print(json.dumps(provider_status(),indent=2));return
    if a.op=="gui":
        from .ui import run
        run(a.db);return
    s=LocalSchedule(a.db);now=int(time.time())
    try:
        if a.op=="create":
            with a.prompt_file.open("rb") as f:
                raw=f.read(65537)
            if len(raw)>65536: raise ValueError("task file too large")
            result={"task_id":s.create(a.title,raw.decode("utf-8"),a.local_time,a.timezone,a.fold,a.every_minutes)}
        elif a.op=="list":
            result=s.tasks()
            for row in result:
                row["first_due_utc"]=instant(row["first_due"])
                row["next_due_utc"]=instant(row["next_due"]) if row["next_due"] is not None else None
        elif a.op=="events":result=s.events()
        elif a.op=="poll":result={"local_event_ids":s.poll(now),"remaining_due_tasks":s.backlog(now),"external_delivery":False}
        elif a.op=="show-local-plan":result=s.plan(a.task)
        elif a.op=="prepare-provider-plan":result=s.provider_plan(a.task,now)
        elif a.op=="pause":result={"changed":s.pause(a.task)}
        elif a.op=="resume":result={"changed":s.resume(a.task,now)}
        elif a.op=="cancel":result={"changed":s.cancel(a.task)}
        elif a.op=="review":
            attempt=s.begin_local_review(a.event,now)
            result={"local_review_receipt":s.finish_local_review(a.event,attempt,now) if attempt else None,"external_delivery":False}
        elif a.op=="simulate-reminder":result=simulate_reminder(s,a.event,now)
        elif a.op=="simulate-task":result=simulate_task(s,a.task,now)
        else:result={"held_uncertain":s.recover_uncertain(a.event,a.attempt),"external_delivery":False}
        print(json.dumps(result,indent=2,ensure_ascii=False))
    finally:s.close()
if __name__=="__main__":main()
