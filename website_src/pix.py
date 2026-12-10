"""Pixel audit: baselines, dots-to-icon centring, symmetric insets, equal gutters, text inside padding boxes."""
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'
JS='''()=>{
 const q=(s,r=document)=>[...r.querySelectorAll(s)], R=e=>e.getBoundingClientRect(), C=e=>{const r=R(e);return r.top+r.height/2};
 const B='.website_blueprint_hero__'; const out={};
 // baseline of title vs hint via zero-size inline-block probes
 const base=el=>{const p=document.createElement('span'); p.style.cssText='display:inline-block;width:0;height:0;vertical-align:baseline'; el.prepend(p); const y=R(p).bottom; p.remove(); return y};
 const t=document.querySelector(B+'title'), h=document.querySelector(B+'hint'); out.baseline = (t&&h)? +(base(t)-base(h)).toFixed(2) : 'n/a';
 // dots centred on lead
 out.dots = q(B+'card').filter(c=>c.offsetParent && c.querySelector(B+'more') && c.querySelector(B+'icon, '+B+'badge') && !c.className.includes('--row')).map(c=>{const lead=c.querySelector(B+'icon')||c.querySelector(B+'badge'); const m=c.querySelector(B+'more'); return +(C(m)-C(lead)).toFixed(2)});
 // first name line centre vs icon centre (context + outcomes)
 out.nameVsIcon = q(B+'context '+B+'card, '+B+'outcome').map(c=>{const i=c.querySelector(B+'icon'), n=c.querySelector(B+'name'); const cs=getComputedStyle(n); const lh=parseFloat(cs.lineHeight), pt=parseFloat(cs.paddingTop); return +((R(n).top+pt+lh/2)-C(i)).toFixed(2)});
 // symmetric insets of cards in their containers
 const inset=(c,sel)=>{const e=document.querySelector(sel); if(!e) return null; const r=R(e); const kids=q(B+'card',e).filter(k=>k.offsetParent); if(!kids.length) return null; const l=Math.min(...kids.map(k=>R(k).left))-r.left, rr=r.right-Math.max(...kids.map(k=>R(k).right)); return [+l.toFixed(2),+rr.toFixed(2)]};
 out.engineInset=inset(null,B+'engine'); out.behindInset=inset(null,B+'behind');
 // gutters between sibling cards
 const gaps=sel=>{const k=q(sel).filter(e=>e.offsetParent).map(R).sort((a,b)=>a.left-b.left); return k.slice(1).map((r,i)=>+(r.left-k[i].right).toFixed(2))};
 out.stepGaps=gaps(B+'card--step'); out.ctxGaps=gaps(B+'context '+B+'card'); out.outGaps=gaps(B+'outcome');
 // board edges: context row, engine, outcomes share left and right edges
 const e=s=>{const x=document.querySelector(s); return x? [+R(x).left.toFixed(2), +R(x).right.toFixed(2)]:null};
 out.edges={ctx:e(B+'zone--context'), engine:e(B+'engine'), out:e(B+'zone--outcomes')};
 // text never touches card edge: min distance from any text node box to the card border
 out.tight = q(B+'card, '+B+'outcome').filter(c=>c.offsetParent).map(c=>{const cr=R(c); const kids=q(B+'name, '+B+'desc',c); return Math.min(...kids.map(k=>{const r=R(k); return Math.min(r.left-cr.left, cr.right-r.right, r.top-cr.top, cr.bottom-r.bottom)}))}).reduce((a,b)=>Math.min(a,b),999);
 return out}'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(2560,1440),(1920,1080),(1440,900),(1366,768),(1280,720)]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        o=pg.evaluate(JS); print(f'--- {w}x{h}')
        for k,v in o.items(): print('  ',k,v)
        pg.close()
    b.close()
