import sys, json
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'
VP=[(1920,1080),(1440,900),(1280,720)]
JS='''() => {
 const R=e=>e.getBoundingClientRect(); const q=(s,r=document)=>[...r.querySelectorAll(s)];
 const f=document.querySelector('.website_blueprint_hero__frame'); const fs=parseFloat(getComputedStyle(f).fontSize);
 const out={fs, items:[]};
 const sub=(e,x)=>({ x:+(R(e).left).toFixed(2), y:+(R(e).top).toFixed(2), w:+R(e).width.toFixed(2), h:+R(e).height.toFixed(2)});
 // zones
 const cls=s=>document.querySelector('.website_blueprint_hero__'+s);
 for (const s of ['frame','head','layout','board','zone--context','engine','zone--outcomes','side','behind','detail']) { const e=cls(s); if(e) out.items.push([s,sub(e)]); }
 out.cards = q('.website_blueprint_hero__card').map(e=>{const r=R(e); const cs=getComputedStyle(e); return {id:e.id||e.className.slice(-30), x:+r.left.toFixed(1), y:+r.top.toFixed(1), w:+r.width.toFixed(1), h:+r.height.toFixed(1), pad:cs.padding, name: (e.querySelector('.website_blueprint_hero__name')||{}).textContent}});
 // text-overflow check: any element whose scrollHeight > clientHeight inside cards
 out.clip = q('.website_blueprint_hero__card, .website_blueprint_hero__outcome').filter(e=>e.scrollHeight>e.clientHeight+1).map(e=>e.className+':'+e.scrollHeight+'>'+e.clientHeight);
 out.vscroll=[document.documentElement.scrollHeight, innerHeight, document.documentElement.scrollWidth, innerWidth];
 // line counts of names/descs
 out.lines = q('.website_blueprint_hero__name, .website_blueprint_hero__desc, .website_blueprint_hero__tagline').map(e=>{const lh=parseFloat(getComputedStyle(e).lineHeight)||fs*1.3; return [e.textContent.trim().slice(0,32), Math.round(R(e).height/lh)]}).filter(a=>a[1]>2);
 return out; }'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in VP:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2500)
        o=pg.evaluate(JS); print(f'=== {w}x{h} base font {o["fs"]}px  doc {o["vscroll"]}  clipped {o["clip"]}  >2 lines {o["lines"]}')
        for n,r in o['items']: print(f'  {n:16s} x{r["x"]:8.2f} y{r["y"]:8.2f} w{r["w"]:8.2f} h{r["h"]:8.2f}')
        for c in o['cards']: print('   card', c)
        pg.close()
    b.close()
