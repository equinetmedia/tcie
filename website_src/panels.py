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
        for sel in ['step-1','step-2','step-3','step-4','step-5','hub','site-1','site-2','site-3','site-4','site-5','site-6','more-1','more-2','more-3']:
            pg.evaluate("(s)=>document.querySelector(`#wbh-module_17-${s}-btn`).click()", sel); pg.wait_for_timeout(750)
            r=pg.evaluate('''()=>{const d=document.querySelector('.website_blueprint_hero__detail'); return [d.scrollHeight-d.clientHeight]}''')
            res.append(f'{sel}:{"ok" if r[0]<=1 else "+%dpx"%r[0]}')
        print(f'{w}x{h}', ' '.join(res)); pg.close()
    b.close()
