"""For each part: open its panel and report whether the text and link clear the pinned pager (no scroll needed)."""
import sys
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'
VP=[(2560,1440),(1920,1080),(1600,900),(1536,864),(1440,900),(1366,768),(1280,720)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in VP:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        res=[]
        for sel in ['step-1','step-2','step-3','step-4','step-5','context-1','context-2','context-3','platform-1','platform-2','behind-1','behind-2','behind-3','behind-4','behind-5','behind-6']:
            pg.evaluate("(s)=>document.querySelector(`[id$='-${s}-btn']`).click()", sel); pg.wait_for_timeout(750)
            r=pg.evaluate('''()=>{const d=document.querySelector('.website_blueprint_hero__detail'); return [d.scrollHeight-d.clientHeight]}''')
            res.append(f'{sel}:{"ok" if r[0]<=1 else "+%dpx"%r[0]}')
        print(f'{w}x{h}', ' '.join(res)); pg.close()
    b.close()
