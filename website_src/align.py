"""Alignment audit: sibling elements must share tops/heights; insets must be symmetric; report fractional edges."""
import sys, json
from playwright.sync_api import sync_playwright
P='file:///home/claude/website_test/preview.html'
VP=[(2560,1440),(1920,1080),(1600,900),(1440,900),(1366,768),(1280,720),(1280,600),(1024,768),(768,1024),(390,844),(360,740)]
JS='''() => {
 const q=(s,r=document)=>[...r.querySelectorAll(s)]; const R=e=>e.getBoundingClientRect();
 const P='.website_blueprint_hero__';
 const col=(sel, sub)=>{ const cards=q(P+sel).filter(e=>e.offsetParent); if(!cards.length) return null;
   const top=(c,s)=>{const e=s?c.querySelector(P+s):c; return e? R(e).top-R(c).top : null};
   return { n:cards.length, h:cards.map(c=>+R(c).height.toFixed(2)), y:cards.map(c=>+R(c).top.toFixed(2)),
     subs:Object.fromEntries(sub.map(s=>[s, cards.map(c=>{const t=top(c,s); return t==null?null:+t.toFixed(2)})])) } };
 return { fs:getComputedStyle(document.querySelector(P+'frame')).fontSize,
   scrollW:document.documentElement.scrollWidth, vw:innerWidth, scrollH:document.documentElement.scrollHeight, vh:innerHeight,
   step: col('card--step:not(.website_blueprint_hero__card--site)',['badge','name','desc']), site: col('card--site',['num','name','desc']),
   pill: col('card--pill',['name']), spoke: (()=>{ const s=q(P+'spoke').filter(e=>e.offsetParent); if(!s.length) return null;
     const hub=R(document.querySelector(P+'card--hub')); return s.map(e=>{ const r=R(e), li=R(e.parentElement);
       return [+(r.left-(li.left+li.width/2)).toFixed(2), +(e.closest(P+'zone--engine') ? r.bottom-hub.top : hub.bottom-r.top).toFixed(2)] }) })() } }'''
def spread(a): a=[x for x in a if x is not None]; return round(max(a)-min(a),2) if a else 0
with sync_playwright() as p:
    b=p.chromium.launch(); bad=0
    for w,h in VP:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(P); pg.wait_for_timeout(2300)
        o=pg.evaluate(JS); line=f'{w}x{h} fs={o["fs"]} overflowX={o["scrollW"]-o["vw"]} height={o["scrollH"]}/{o["vh"]}'
        issues=[]
        if o['spoke'] and w>=1280:
            bad_s=[s for s in o['spoke'] if abs(s[0])>0.6 or abs(s[1])>0.6]
            if bad_s: issues.append(f'spokes off centre or not meeting the record {bad_s}')
        for k in ('step','site','pill'):
            c=o[k]
            if not c: continue
            if k=='row':   # two-column grid: cards in the same grid row share a top; every card shares a height and name offset
                rows={}
                for y in c['y']: rows.setdefault(round(y), []).append(y)
                if w>=1280 and any(len(v)!=2 for v in list(rows.values())[:-1]): issues.append(f'row grid not paired {list(rows.values())}')
            elif spread(c['y'])>0.5 and w>=1280: issues.append(f'{k} tops differ {spread(c["y"])}')
            if w>=1280 and spread(c['h'])>0.5: issues.append(f'{k} heights differ {c["h"]}')
            for s,v in c['subs'].items():
                if w>=1280 and spread(v)>0.5: issues.append(f'{k}.{s} offset differs {v}')
        print(line, '| OK' if not issues else '| '+'; '.join(issues)); bad+=len(issues)
        pg.close()
    b.close(); print('ISSUES',bad)
