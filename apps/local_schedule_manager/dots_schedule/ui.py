"""Astra: optional standalone Tk desktop view, no web server or provider connection."""
import time
import sqlite3
from datetime import datetime, timezone
from .store import LocalSchedule, instant

def run(db_path):
    import tkinter as tk
    from tkinter import ttk, messagebox
    s=LocalSchedule(db_path);root=tk.Tk();root.title("Local Schedule Manager")
    root.geometry("820x670");root.minsize(540,540)
    root.columnconfigure(0,weight=1);root.rowconfigure(2,weight=1)
    ttk.Label(root,text="External task execution unavailable. This app manages local reminders and review receipts only.",wraplength=740).grid(row=0,column=0,sticky="ew",padx=10,pady=8)
    frame=ttk.Frame(root,padding=10);frame.grid(row=1,column=0,sticky="ew");frame.columnconfigure(1,weight=1)
    variables={k:tk.StringVar(value=v) for k,v in [("Title",""),("Local time",datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")),("IANA timezone","UTC"),("Fold (0 or 1, optional)",""),("Repeat UTC minutes (optional)","")]}
    for i,(name,value) in enumerate(variables.items()):
        ttk.Label(frame,text=name).grid(row=i,column=0,sticky="w");ttk.Entry(frame,textvariable=value).grid(row=i,column=1,sticky="ew",pady=2)
    ttk.Label(frame,text="Owner authored local task").grid(row=5,column=0,sticky="nw")
    prompt=tk.Text(frame,height=4,wrap="word");prompt.grid(row=5,column=1,sticky="ew")
    notice=tk.StringVar()
    panes=ttk.Panedwindow(root,orient="vertical");panes.grid(row=2,column=0,sticky="nsew",padx=10)
    tasks=ttk.Treeview(panes,columns=("title","state","next"),show="headings",selectmode="browse")
    for c,w in (("title",230),("state",130),("next",240)):tasks.heading(c,text=c.title());tasks.column(c,width=w)
    events=ttk.Treeview(panes,columns=("task","state","due"),show="headings",selectmode="browse")
    for c,w in (("task",230),("state",130),("due",240)):events.heading(c,text=c.title());events.column(c,width=w)
    panes.add(tasks,weight=1);panes.add(events,weight=1)
    def reload():
        selections={w:w.selection() for w in (tasks,events)}
        for w in (tasks,events):
            for item in w.get_children():w.delete(item)
        rows=s.tasks();titles={r["id"]:r["title"] for r in rows}
        for r in rows:tasks.insert("", "end",iid=r["id"],values=(r["title"],r["state"],instant(r["next_due"]) if r["next_due"] is not None else "None"))
        for r in s.events():events.insert("","end",iid=r["id"],values=(titles.get(r["task_id"],"Unknown"),r["state"],instant(r["due"])))
        for w,selected in selections.items():
            if selected and w.exists(selected[0]):w.selection_set(selected[0]);w.focus(selected[0])
    def action(fn):
        try: fn();reload()
        except (ValueError,OSError,sqlite3.Error) as e:messagebox.showerror("Local schedule",str(e))
    def add():
        v={k:x.get() for k,x in variables.items()}
        s.create(v["Title"],prompt.get("1.0","end-1c"),v["Local time"],v["IANA timezone"],int(v["Fold (0 or 1, optional)"]) if v["Fold (0 or 1, optional)"] else None,int(v["Repeat UTC minutes (optional)"]) if v["Repeat UTC minutes (optional)"] else None)
        prompt.delete("1.0","end");variables["Title"].set("")
    def task_action(name):
        if not tasks.selection():raise ValueError("Select a task")
        ident=tasks.selection()[0];getattr(s,name)(ident,int(time.time())) if name=="resume" else getattr(s,name)(ident)
    def poll():
        now=int(time.time());n=len(s.poll(now));notice.set(f"{n} local events; {s.backlog(now)} due tasks still need polling. No external delivery.")
    def review():
        if not events.selection():raise ValueError("Select a local event")
        ident=events.selection()[0];now=int(time.time());attempt=s.begin_local_review(ident,now)
        if attempt is None:raise ValueError("Event not available for local review")
        receipt=s.finish_local_review(ident,attempt,now);notice.set("Local review acknowledged" if receipt else "Review held")
    def provider_plan():
        if not tasks.selection():raise ValueError("Select a task")
        import json
        plan=s.provider_plan(tasks.selection()[0],int(time.time()));win=tk.Toplevel(root);win.title("Review local draft for official Scheduled tasks")
        ttk.Label(win,text="Copy only after review; submit using the official Scheduled page. No provider connected.").pack(padx=8,pady=8)
        view=tk.Text(win,wrap="word",width=70,height=18);view.pack(fill="both",expand=True,padx=8,pady=8)
        view.insert("1.0",json.dumps(plan,indent=2,ensure_ascii=False));view.configure(state="disabled")
    ttk.Button(frame,text="Save local schedule",command=lambda:action(add)).grid(row=6,column=1,sticky="e",pady=5)
    bar=ttk.Frame(root,padding=10);bar.grid(row=3,column=0,sticky="ew")
    for i,(name,fn) in enumerate([("Poll local due",poll),("Pause",lambda:task_action("pause")),("Resume",lambda:task_action("resume")),("Cancel",lambda:task_action("cancel")),("Acknowledge locally",review),("View provider draft",provider_plan)]):ttk.Button(bar,text=name,command=lambda f=fn:action(f)).grid(row=i//3,column=i%3,padx=3,pady=3,sticky="w")
    ttk.Label(root,textvariable=notice,wraplength=700).grid(row=4,column=0,sticky="ew",padx=10,pady=8)
    reload()
    timer=None
    def periodic():
        nonlocal timer
        try:poll();reload()
        except (ValueError,OSError,sqlite3.Error):notice.set("Local polling held; check the database.")
        timer=root.after(30000,periodic)
    timer=root.after(1000,periodic)
    def close():
        if timer is not None:root.after_cancel(timer)
        s.close();root.destroy()
    root.protocol("WM_DELETE_WINDOW",close);root.mainloop()
