"""Independent offline Dots planning companion, not provisioning."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import stat
import sys
from typing import Any

ROOT=Path(__file__).resolve().parent
DATA=json.loads((ROOT/'data.json').read_text(encoding='utf-8'))
MAX_CONFIG=16384
CLIENTS={'desktop_web','desktop_app'}
DAYS={'daily','weekdays','weekly'}

class Invalid(ValueError): pass
def exact_object(value: Any, keys: set[str]) -> bool:
    return type(value) is dict and set(value)==keys
def checked(value: Any) -> dict:
    if not exact_object(value,{'schema','platform','role','client','template','schedule'}): raise Invalid('invalid_config_fields')
    if type(value['schema']) is not int or value['schema']!=DATA['schema']: raise Invalid('invalid_schema')
    for name,allowed in [('platform',DATA['platforms']),('role',DATA['roles']),('client',CLIENTS),('template',DATA['templates'])]:
        if type(value[name]) is not str or value[name] not in allowed: raise Invalid('invalid_'+name)
    if value['client']=='desktop_app' and value['platform'] not in ('windows','macos'): raise Invalid('select_desktop_web_on_linux')
    s=value['schedule']
    if s is not None:
        if not exact_object(s,{'cadence','time','timezone','days'}): raise Invalid('invalid_schedule_fields')
        if type(s['cadence']) is not str or s['cadence'] not in DAYS: raise Invalid('invalid_cadence')
        if type(s['time']) is not str or not re.fullmatch(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]',s['time']): raise Invalid('invalid_time')
        if type(s['timezone']) is not str or s['timezone'] not in DATA['timezones']: raise Invalid('select_template_timezone')
        if type(s['days']) is not int or not 1<=s['days']<=90: raise Invalid('invalid_days')
    return {**value,'schedule':None if s is None else dict(s)}
def pairs(values):
    result={}
    for k,v in values:
        if k in result: raise Invalid('duplicate_key')
        result[k]=v
    return result
def constant(_): raise Invalid('invalid_number')
def read_config(path: Path) -> dict:
    # Only an explicit user-selected small regular configuration file; no secrets.
    try:
        before=path.lstat()
        if not stat.S_ISREG(before.st_mode) or getattr(before,'st_file_attributes',0)&0x400 or before.st_size>MAX_CONFIG: raise Invalid('invalid_config_file')
        fd=os.open(path,os.O_RDONLY|getattr(os,'O_NOFOLLOW',0)|getattr(os,'O_NONBLOCK',0)|getattr(os,'O_BINARY',0))
        with os.fdopen(fd,'rb') as f:
            opened=os.fstat(f.fileno())
            if not stat.S_ISREG(opened.st_mode) or (opened.st_dev,opened.st_ino)!=(before.st_dev,before.st_ino): raise Invalid('config_changed')
            raw=f.read(MAX_CONFIG+1);after=os.fstat(f.fileno())
            if len(raw)>MAX_CONFIG or (opened.st_size,opened.st_mtime_ns)!=(after.st_size,after.st_mtime_ns): raise Invalid('config_changed')
        return checked(json.loads(raw.decode('utf-8','strict'),object_pairs_hook=pairs,parse_constant=constant))
    except Invalid: raise
    except (OSError,ValueError,TypeError,RecursionError): raise Invalid('invalid_config_file') from None
def plan(value: dict) -> dict:
    c=checked(value);r=c['role'];template=DATA['templates'][c['template']]
    steps=[
        {'id':'access','text':'Open Dots in the intended account and workspace. Follow the official setup prompts if available.','link':DATA['links']['open_dots']},
        {'id':'role','text':('Use your own eligible personal account.' if r=='personal' else 'Confirm the applicable workspace role. Ask the administrator about the exact missing capability.' if r=='managed_member' else 'Review eligible workspace permissions with the security administrator. Do not enable unrelated access; each member sets up their own Dot.'),'link':DATA['links']['start'] if r=='personal' else DATA['links']['workspace']},
        {'id':'scope','text':'Connect only the service needed for the selected task, through the official app interface. Verify read versus write permission. Local computer access is optional.','link':DATA['links']['computers']},
        {'id':'first_task','text':'Review and copy the selected draft into the intended Dot yourself.','link':DATA['links']['learn']},
        {'id':'verify','text':'Inspect Activity and verify the delivered result against the request. Review permissions and pause or cancel the original task when appropriate.','link':DATA['links']['tasks']},
    ]
    return {'schema':1,'version':DATA['version'],'status':'local_draft_only','platform':c['platform'],'role':r,'client':c['client'],'steps':steps,'first_prompt':template['prompt'],'schedule_draft':schedule_draft(c),'limitations':['No account access, provisioning, app connection, permission change or saved schedule is performed.','Actual eligibility, effective schedule, usage and notifications must be verified in ChatGPT.','Separate delegated Work or Codex tasks can consume their normal allowance.']}
def schedule_draft(c:dict) -> dict|None:
    s=c['schedule']
    if s is None:return None
    prompt=('Review this recurring draft before submitting it. '+DATA['templates'][c['template']]['prompt']+
            f" Request the check {DATA['cadences'][s['cadence']]} at {s['time']} {s['timezone']} for {s['days']} days. Notify me in private ChatGPT only for a material change or decision. Confirm the actual saved schedule and stop at the end; do not create duplicates.")
    return {'schema':1,'version':DATA['version'],'status':'draft_not_scheduled','template':c['template'],'cadence':s['cadence'],'local_time':s['time'],'timezone':s['timezone'],'duration_days':s['days'],'prompt':prompt,'activation_required':True}
def write_new(path:Path,data:dict):
    # Explicit export only; exclusive create means existing files never overwritten.
    raw=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode()
    try:
        with os.fdopen(os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_BINARY',0),0o600),'wb') as f:
            f.write(raw);f.flush();os.fsync(f.fileno())
    except OSError: raise Invalid('export_failed_or_exists') from None
def default_config():
    platform="windows" if sys.platform.startswith("win") else "macos" if sys.platform=="darwin" else "linux"
    return checked({**DATA["defaults"],"platform":platform})

def capabilities():
    return {'schema':1,'version':DATA['version'],'sources_checked':DATA['sources_checked'],'mode':'offline_planner','platforms':DATA['platforms'],'roles':DATA['roles'],'clients':sorted(CLIENTS),'templates':list(DATA['templates']),'schedule_export':'opt_in_local_json_draft','account_access':False,'provisioning':False,'network_calls':False,'automatic_settings':False,'automatic_schedule_activation':False,'native_host_integration':False,'linux_route':'desktop_web','official_links':DATA['links']}
def main(argv=None):
    parser=argparse.ArgumentParser(description='Offline Dots setup planner. No account or network access.')
    parser.add_argument('--config',type=Path,help='Optional local JSON configuration')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--dry-run',action='store_true',help='Show plan without writes (default)')
    group.add_argument('--validate',action='store_true',help='Validate the local configuration')
    group.add_argument('--capabilities',action='store_true',help='Print machine-readable capabilities')
    group.add_argument('--export-schedule',type=Path,metavar='NEW_FILE',help='Explicitly create one local schedule draft')
    args=parser.parse_args(argv)
    try:
        if args.capabilities:
            if args.config is not None:raise Invalid('config_not_needed_for_capabilities')
            result=capabilities()
        else:
            c=read_config(args.config) if args.config else default_config()
            if args.validate:result={'status':'valid_local_config','version':DATA['version']}
            elif args.export_schedule:
                result=schedule_draft(c)
                if result is None:raise Invalid('no_schedule_selected')
                write_new(args.export_schedule,result)
                result={'status':'local_draft_saved','activation_required':True,'version':DATA['version']}
            else:result=plan(c)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except Invalid as exc:
        print(json.dumps({'status':'held','reason':str(exc),'version':DATA['version']}),file=sys.stderr);return 2
if __name__=='__main__': raise SystemExit(main())
