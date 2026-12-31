/* Astra: deterministic offline guide model. No account or network calls. */
(function(root){
'use strict';
const D=root.GUIDE_DATA;
const exact=(v,keys)=>v!==null&&typeof v==='object'&&Object.getPrototypeOf(v)===Object.prototype&&Object.keys(v).length===keys.length&&keys.every(k=>Object.hasOwn(v,k));
const choice=(v,values)=>typeof v==='string'&&values.includes(v);
function checked(v){
  if(!exact(v,['schema','platform','role','client','template','schedule']))throw Error('invalid_config_fields');
  if(!Number.isInteger(v.schema)||v.schema!==D.schema)throw Error('invalid_schema');
  for(const [k,options] of [['platform',Object.keys(D.platforms)],['role',Object.keys(D.roles)],['client',['desktop_web','desktop_app']],['template',Object.keys(D.templates)]])if(!choice(v[k],options))throw Error('invalid_'+k);
  if(v.client==='desktop_app'&&!['windows','macos'].includes(v.platform))throw Error('select_desktop_web_on_linux');
  const s=v.schedule;
  if(s!==null){
    if(!exact(s,['cadence','time','timezone','days']))throw Error('invalid_schedule_fields');
    if(!choice(s.cadence,Object.keys(D.cadences)))throw Error('invalid_cadence');
    if(typeof s.time!=='string'||!/^(?:[01][0-9]|2[0-3]):[0-5][0-9]$/.test(s.time))throw Error('invalid_time');
    if(!choice(s.timezone,D.timezones))throw Error('select_template_timezone');
    if(!Number.isInteger(s.days)||s.days<1||s.days>90)throw Error('invalid_days');
  }
  return {...v,schedule:s===null?null:{...s}};
}
function scheduleDraft(v){
  const c=checked(v),s=c.schedule;
  if(s===null)return null;
  const prompt='Review this recurring draft before submitting it. '+D.templates[c.template].prompt+
    ' Request the check '+D.cadences[s.cadence]+' at '+s.time+' '+s.timezone+' for '+s.days+' days. Notify me in private ChatGPT only for a material change or decision. Confirm the actual saved schedule and stop at the end; do not create duplicates.';
  return {schema:1,version:D.version,status:'draft_not_scheduled',template:c.template,cadence:s.cadence,local_time:s.time,timezone:s.timezone,duration_days:s.days,prompt,activation_required:true};
}
function plan(v){
  const c=checked(v),r=c.role,template=D.templates[c.template];
  const steps=[
    {id:'access',text:'Open Dots in the intended account and workspace. Follow the official setup prompts if available.',link:D.links.open_dots},
    {id:'role',text:r==='personal'?'Use your own eligible personal account.':r==='managed_member'?'Confirm the applicable workspace role. Ask the administrator about the exact missing capability.':'Review eligible workspace permissions with the security administrator. Do not enable unrelated access; each member sets up their own Dot.',link:r==='personal'?D.links.start:D.links.workspace},
    {id:'scope',text:'Connect only the service needed for the selected task, through the official app interface. Verify read versus write permission. Local computer access is optional.',link:D.links.computers},
    {id:'first_task',text:'Review and copy the selected draft into the intended Dot yourself.',link:D.links.learn},
    {id:'verify',text:'Inspect Activity and verify the delivered result against the request. Review permissions and pause or cancel the original task when appropriate.',link:D.links.tasks}
  ];
  return {schema:1,version:D.version,status:'local_draft_only',platform:c.platform,role:r,client:c.client,steps,first_prompt:template.prompt,schedule_draft:scheduleDraft(c),limitations:['No account access, provisioning, app connection, permission change or saved schedule is performed.','Actual eligibility, effective schedule, usage and notifications must be verified in ChatGPT.','Separate delegated Work or Codex tasks can consume their normal allowance.']};
}
root.GuideSetup={checked,plan,scheduleDraft};
})(globalThis);
