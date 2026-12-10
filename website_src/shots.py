import sys, json
from playwright.sync_api import sync_playwright
P = 'file:///home/claude/website_test/preview.html'
VP = [(2560,1440),(1920,1080),(1440,900),(1366,768),(1280,720),(1024,768),(768,1024),(390,844),(360,740)]
only = sys.argv[1:] 
with sync_playwright() as p:
    b = p.chromium.launch()
    for w,h in VP:
        if only and f'{w}x{h}' not in only: continue
        pg = b.new_page(viewport={'width':w,'height':h})
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.goto(P); pg.wait_for_timeout(2600)
        info = pg.evaluate('''() => { const s=document.querySelector('.website_blueprint_hero'); const r=s.getBoundingClientRect();
          const f=s.querySelector('.website_blueprint_hero__frame');
          return {heroH: Math.round(r.height), docW: document.documentElement.scrollWidth, base: getComputedStyle(f).fontSize,
                  open: [...s.querySelectorAll('[aria-expanded=true]')].map(b=>b.id), detailIn: s.querySelector('.website_blueprint_hero__detail').parentElement.className}}''')
        print(f'{w}x{h}', json.dumps(info), errs[:2])
        pg.screenshot(path=f'/home/claude/website_test/{w}x{h}.png', full_page=False)
        pg.close()
    b.close()
