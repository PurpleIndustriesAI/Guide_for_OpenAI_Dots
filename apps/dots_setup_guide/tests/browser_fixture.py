"""Optional actual offline Chromium fixture. No external destinations."""
from pathlib import Path
import json,os,tempfile,time
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def run():
 with tempfile.TemporaryDirectory() as tmp,sync_playwright() as pw:
  binary=os.environ.get('CHROMIUM_BINARY')
  browser=pw.chromium.launch(executable_path=binary,headless=True,chromium_sandbox=True)
  with browser.new_context(accept_downloads=True,offline=True) as context:
   external=[]
   context.on('request',lambda r:external.append(r.url) if r.url.startswith(('http:','https:')) else None)
   results=[]
   for width in (320,390,1080,1920):
    page=context.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
    start=time.perf_counter();page.goto((ROOT/'index.html').as_uri());page.locator('#status').wait_for();page.locator('#steps li').first.wait_for()
    elapsed=round((time.perf_counter()-start)*1000,2)
    assert page.locator('#steps li').count()==5
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    page.select_option('#platform','ubuntu');assert page.locator('#client').input_value()=='desktop_web'
    page.select_option('#role','workspace_admin');assert 'security administrator' in page.locator('#steps').inner_text()
    page.check('#schedule');assert page.locator('#schedule-output').is_visible()
    with page.expect_download() as download:page.click('#download')
    target=Path(tmp)/f'draft-{width}.json';download.value.save_as(target)
    draft=json.loads(target.read_text());assert draft['status']=='draft_not_scheduled' and draft['activation_required'] is True
    page.uncheck('#schedule');assert not page.locator('#schedule-output').is_visible()
    assert not errors,errors
    results.append({'width':width,'render_ms':elapsed,'overflow':False,'draft_export':True})
    page.close()
   assert not external,external
  browser.close()
 print(json.dumps({'browser':'Chromium offline','viewports':results,'external_requests':0},indent=2))
if __name__=='__main__':run()
