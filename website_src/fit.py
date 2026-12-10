import sys, re
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'
VP=[(2560,1440),(1920,1080),(1600,900),(1536,864),(1440,900),(1366,768),(1280,800),(1280,720),(1280,600),(2560,1080),(3440,1440)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in VP:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        r=pg.evaluate('''()=>{const s=document.querySelector('.website_blueprint_hero'); const f=s.querySelector('.website_blueprint_hero__frame');
          const cs=getComputedStyle(f); return {fs:parseFloat(cs.fontSize), h:Math.round(s.getBoundingClientRect().height), doc:document.documentElement.scrollHeight, bot:Math.round(document.querySelector('.website_blueprint_hero__source').getBoundingClientRect().bottom)}}''')
        print(f'{w}x{h}: fs={r["fs"]:.2f} hero={r["h"]} doc={r["doc"]} {"FITS" if r["doc"]<=h else "OVER by %d"%(r["doc"]-h)}')
        pg.close()
    b.close()
