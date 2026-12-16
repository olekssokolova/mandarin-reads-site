import subprocess,sys,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen([sys.executable,'-m','http.server','8123','-d','/home/claude/mandarin-reads-site'],stdout=-3,stderr=-3);time.sleep(1)
bad=0
with sync_playwright() as p:
  b=p.chromium.launch()
  for k in('','ru/','vi/','ko/'):
    for w in(1400,800,390):
      for pg in('index.html','hsk-1.html','hsk-5.html'):
        g=b.new_page(viewport={'width':w,'height':800});g.goto('http://localhost:8123/'+k+pg)
        for n in(0,3,5):
          r=g.locator('.zh ruby').nth(n);r.scroll_into_view_if_needed();b0=r.bounding_box();r.click();g.wait_for_timeout(80);b1=r.bounding_box();q=g.locator('#gloss').bounding_box()
          over=not(q['y']>=b1['y']+b1['height'] or q['y']+q['height']<=b1['y'])
          if abs(b0['width']-b1['width'])>2 or abs(b0['height']-b1['height'])>2 or over or q['x']<0 or q['x']+q['width']>w: bad+=1;print('BAD',k,w,pg,n,b0,b1,q)
        if pg=='hsk-1.html' and k in('','vi/'): g.screenshot(path=f'fix{k[:2]}{w}.png')
        g.close()
sv.terminate();print('problems:',bad)
