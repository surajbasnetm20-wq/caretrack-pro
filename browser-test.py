from playwright.sync_api import sync_playwright
import subprocess, time
server=subprocess.Popen(['python','-m','http.server','8766'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('https://caretrack.test/**',lambda r:r.fulfill(path=__import__('pathlib').Path(r.request.url.split('caretrack.test/')[1] or 'index.html')));page.goto('https://caretrack.test/');page.wait_for_selector('.premium-welcome');page.screenshot(path='/mnt/data/CareTrack-V6-preview.png',full_page=True)
  for k in ['assistant','planner','career','training','analytics','rules','search','privacy']:
   page.evaluate(f'openPremium("{k}")');assert page.locator('#premiumPanel').inner_text()
  for k in ['voice','pay','check','budget','fitness','calendar']:
   page.evaluate(f'premiumTab="";openSmart("{k}")');assert page.locator('#smartPanel').inner_text()
  page.evaluate('openPremium("career")');page.locator('[name=label]').fill('Test certificate');page.locator('#premiumForm button').click();assert 'Test certificate' in page.locator('#premiumPanel').inner_text();page.reload();page.evaluate('openPremium("career")');assert 'Test certificate' in page.locator('#premiumPanel').inner_text();assert not errors,errors
  print('14 module render checks, career save/reload, no uncaught page errors');b.close()
finally:server.terminate()
