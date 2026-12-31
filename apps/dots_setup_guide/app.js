/* Astra offline UI. Only explicit user clicks copy or export local drafts. */
(function(){
'use strict';
const D=globalThis.GUIDE_DATA,G=globalThis.GuideSetup,$=id=>document.getElementById(id);
let current=null;
function options(select,values){for(const [value,label] of Object.entries(values)){const opt=document.createElement('option');opt.value=value;opt.textContent=label;select.append(opt);}}
options($('platform'),D.platforms);options($('role'),D.roles);options($('template'),Object.fromEntries(Object.entries(D.templates).map(([k,v])=>[k,v.label])));options($('cadence'),D.cadences);options($('timezone'),Object.fromEntries(D.timezones.map(x=>[x,x])));
for(const k of ['platform','role','client','template'])$(k).value=D.defaults[k];
const detected=navigator.platform||'';if(/^Win/.test(detected))$('platform').value='windows';else if(/^Mac/.test(detected))$('platform').value='macos';
$('cadence').value='weekdays';$('timezone').value='UTC';
function link(url,label){const a=document.createElement('a');a.href=url;a.target='_blank';a.rel='noopener noreferrer';a.textContent=label;return a;}
for(const [k,label] of [['start','Official setup'],['workspace','Workspace controls'],['computers','Computers and apps'],['tasks','Tasks and schedules'],['privacy','Privacy'],['usage','Usage'],['status','Service status'],['support','Help center']])$('refs').append(link(D.links[k],label));
function read(){return {schema:1,platform:$('platform').value,role:$('role').value,client:$('client').value,template:$('template').value,schedule:$('schedule').checked?{cadence:$('cadence').value,time:$('time').value,timezone:$('timezone').value,days:Number($('days').value)}:null};}
function render(){
 const desktopSupported=['windows','macos'].includes($('platform').value);
 $('client').querySelector('[value="desktop_app"]').disabled=!desktopSupported;
 if(!desktopSupported)$('client').value='desktop_web';
 $('platform-note').textContent=desktopSupported?'Use the official desktop app if installed, or a desktop browser.':'Use a desktop browser on Linux. No native Linux desktop integration is claimed.';
 $('schedule-fields').hidden=!$('schedule').checked;
 try{
  current=G.plan(read());$('status').textContent='Local draft only · ready for your review';
  $('steps').replaceChildren(...current.steps.map(step=>{const li=document.createElement('li');li.append(document.createTextNode(step.text+' '),link(step.link,'Official guide'));return li;}));
  $('prompt').value=current.first_prompt;$('copy').disabled=false;
  $('limitations').replaceChildren(...current.limitations.map(text=>{const e=document.createElement('li');e.textContent=text;return e;}));
  $('schedule-output').hidden=current.schedule_draft===null;$('download').disabled=current.schedule_draft===null;
  $('schedule-prompt').value=current.schedule_draft?.prompt??'';
 }catch{
  current=null;$('status').textContent='Review the selected options';$('steps').replaceChildren();$('prompt').value='';$('copy').disabled=true;$('schedule-output').hidden=true;$('download').disabled=true;
 }
}
for(const id of ['platform','role','client','template','schedule','cadence','time','timezone','days'])$(id).addEventListener('change',render);
$('days').addEventListener('input',render);
$('copy').addEventListener('click',async()=>{if(!current)return;try{await navigator.clipboard.writeText(current.first_prompt);$('copy-status').textContent='Draft copied. Paste it into the intended Dot yourself.';}catch{$('prompt').focus();$('prompt').select();$('copy-status').textContent='Text selected. Use your browser copy command.';}});
$('download').addEventListener('click',()=>{if(!current?.schedule_draft)return;const blob=new Blob([JSON.stringify(current.schedule_draft,null,2)+'\n'],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='dots_schedule_draft.json';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);});
render();
})();
