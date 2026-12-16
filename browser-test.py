from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,time
server=subprocess.Popen(['python','-m','http.server','8766','--bind','127.0.0.1'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 time.sleep(.5)
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True,color_scheme='dark'); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:8766/');page.wait_for_selector('.greeting61'); print('loaded')
  page.evaluate('month="2026-12"; db.shifts.push({id:"demo",date:"2026-12-17",start:"07:45",end:"20:00",break:60,rate:12.81,employer:"Allingham",type:"Day",status:"Planned",color:"#3478f6"});save()')
  for k in ['home','calendar','wallet','fitness','more']:
   page.locator(f'nav button[onclick="go61(\'{k}\')"]').click();assert page.locator('nav .active').count()==1;assert page.locator('nav .active').get_attribute('onclick')==f"go61('{k}')";page.screenshot(path=f'/mnt/data/CareTrack-6.1-{k}.png');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');print(k,'passed')
  for k in ['assistant','planner','career','training','analytics','rules','search','privacy']:
   page.evaluate(f'openPremium("{k}")');assert page.locator('#premiumPanel').inner_text()
  for k in ['voice','pay','check','budget','fitness','calendar']:
   page.evaluate(f'openSmart("{k}")');assert page.locator('#smartPanel').inner_text()
  page.evaluate('openPremium("career")');page.locator('[name=label]').fill('Test certificate');page.locator('#premiumForm button').click();assert 'Test certificate' in page.locator('#premiumPanel').inner_text();page.reload();page.evaluate('openPremium("career")');assert 'Test certificate' in page.locator('#premiumPanel').inner_text();assert not errors,errors
  print('14 module renders and career persistence passed');b.close()
finally:server.terminate()
