"""QA for website_blueprint_hero (parallel tracks + hub + loop): interaction, keyboard, no-JS, reduced motion, theme isolation, axe-core (WCAG 2.1 AA)."""
import json
from playwright.sync_api import sync_playwright
P = 'file:///home/claude/website_test/preview.html'
NOJS = 'file:///home/claude/website_test/preview-nojs.html'
AXE = open('/home/claude/axe/node_modules/axe-core/axe.min.js').read()
fails = []
def check(label, ok, extra=''):
    print(('PASS ' if ok else 'FAIL ') + label + (f'  {extra}' if extra else '')); (None if ok else fails.append(label))

def axe(pg, label):
    pg.wait_for_timeout(700)   # let one-shot transitions (0.3s) and the signal path finish before measuring contrast
    pg.add_script_tag(content=AXE)
    r = pg.evaluate("""async () => { const r = await axe.run(document.querySelector('.website_blueprint_hero'),
        {runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']}});
        return r.violations.map(v => v.id + ' (' + v.nodes.length + '): ' + v.nodes.slice(0,2).map(n => n.target.join(' ')).join(' | ')); }""")
    check(f'axe WCAG 2.1 AA, {label}', not r, '; '.join(r[:4]))

S = '.website_blueprint_hero'
I = '#wbh-module_17-'
with sync_playwright() as p:
    b = p.chromium.launch()

    # ---- desktop 1920: popup model (nothing selected on load; selection opens a modal <dialog>; closing keeps the selection)
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(P); pg.wait_for_timeout(1600)
    vis = lambda: pg.evaluate(f"[...document.querySelectorAll('{S}__panel')].filter(p => !p.hidden).map(p => p.id.replace('wbh-module_17-',''))")
    modal = lambda: pg.evaluate(f"document.querySelector('{S}__detail').matches(':modal')")
    exp = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} [aria-expanded=true]')].map(b=>b.id)")
    sel = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} .is-selected')].map(b=>b.id)")
    esc = lambda: (pg.keyboard.press('Escape'), pg.wait_for_timeout(120))
    check('desktop: nothing selected on load, popup closed', exp() == [] and not modal(), str(exp()))
    check('desktop: 5 Engine steps, 6 website steps, 1 record, 3 extras', pg.evaluate(f"""[document.querySelectorAll('{S} [data-wbh-track=engine]').length, document.querySelectorAll('{S} [data-wbh-track=site]').length,
        document.querySelectorAll('{S}__card--hub').length, document.querySelectorAll('{S}__card--pill').length]""") == [5, 6, 1, 3])
    check('desktop: spokes = 4 Engine + 6 website, one turned round (the loop)', pg.evaluate(f"[document.querySelectorAll('{S}__spoke').length, document.querySelectorAll('{S}__spoke--back').length]") == [10, 1])
    pg.click(I + 'step-3-btn')
    check('desktop: click Step 3 opens the popup with only its panel', modal() and vis() == ['step-3'], str(vis()))
    check('desktop: aria-expanded follows the open popup', exp() == ['wbh-module_17-step-3-btn'])
    name = pg.evaluate(f"document.querySelector('{S}__detail').getAttribute('aria-label')")
    check('desktop: popup is named by the panel title', name == 'Commercial Systems', name)
    esc()
    check('desktop: Esc closes the popup', not modal())
    check('desktop: closing keeps the card selected, collapsed, and focused', sel() == ['wbh-module_17-step-3-btn'] and exp() == [] and pg.evaluate("document.activeElement.id") == 'wbh-module_17-step-3-btn', f'{sel()} {exp()}')
    pg.click(I + 'step-3-btn'); check('desktop: clicking the selected card reopens the popup', modal())
    pg.click(f'{S}__close'); pg.wait_for_timeout(120); check('desktop: close button closes the popup', not modal())
    pg.click(I + 'more-3-btn'); check('desktop: extra opens its panel (Where to start)', modal() and vis() == ['more-3'])
    pg.mouse.click(10, 10); pg.wait_for_timeout(120); check('desktop: backdrop click closes the popup', not modal())
    pg.click(I + 'hub-btn'); check('desktop: the record opens its panel', vis() == ['hub'])
    esc()
    pg.click(I + 'site-3-btn')
    rel = pg.evaluate(f"document.querySelector('{I}site-3 {S}__relation').textContent.replace(/\\s+/g,' ').trim()")
    check('desktop: website step panel names the Engine step it draws on', 'Draws on' in rel and 'Commercial Positioning' in rel, rel)
    esc()
    pg.click(I + 'step-4-btn')
    used = pg.evaluate(f"[...document.querySelectorAll('{I}step-4 {S}__involves--used li')].map(l => l.textContent.trim())")
    check('desktop: Engine step panel lists the website steps that use it', used == ['Smart Goal Setting', 'Monitoring & Improving'], str(used))
    esc()
    rb = pg.evaluate(f"document.querySelector('{I}site-6 {S}__relation').textContent.replace(/\\s+/g,' ').trim()")
    check('desktop: the loop step says it feeds back into Commercial Data', 'Feeds back into' in rb and 'Commercial Data' in rb, rb)
    pg.focus(I + 'step-1-btn'); pg.keyboard.press('Tab'); pg.keyboard.press('Enter')
    check('desktop: keyboard Tab + Enter opens Step 2', modal() and vis() == ['step-2'])
    esc(); pg.keyboard.press('Tab'); pg.keyboard.press(' ')
    check('desktop: keyboard Space opens Step 3', modal() and vis() == ['step-3'])
    esc()
    ring = pg.evaluate("getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineWidth")
    check('desktop: visible focus ring on cards', ring.startswith('solid 3px'), ring)
    check('desktop: section tabs hidden', pg.evaluate(f"document.querySelector('{S}__views').hidden") is True)
    bgc = pg.evaluate(f"getComputedStyle(document.querySelector('{S}')).backgroundColor")
    check('desktop: background is transparent by default', bgc in ('rgba(0, 0, 0, 0)', 'rgba(255, 255, 255, 0)', 'transparent'), bgc)
    ff = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__name')).fontFamily")
    check('desktop: Source Sans Pro leads the font stack', ff.startswith('"Source Sans Pro"'), ff)
    pg.click(I + 'step-1-btn')
    st = pg.evaluate(f"""() => {{ const c = document.querySelector('{I}step-1-btn'), a = document.querySelector('{S}__panel:not([hidden]) a') ;
        const cs = getComputedStyle(c); return [cs.textTransform, cs.borderRadius, a ? getComputedStyle(a).color : 'none'] }}""")
    check('theme isolation: hostile button/link styles do not leak', st[0] == 'none' and st[1] == '7px' and st[2] in ('rgb(0, 66, 108)', 'none'), str(st))
    pg.hover(f'{S}__panel:not([hidden]) a'); col = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__panel:not([hidden]) a')).color")
    check('theme isolation: link stays navy on hover', col == 'rgb(0, 66, 108)', col)
    axe(pg, 'desktop 1920 popup open')
    esc()
    h = pg.evaluate("[document.querySelector('.website_blueprint_hero').getBoundingClientRect().height, document.documentElement.scrollWidth]")
    check('desktop: fills the viewport exactly, no sideways scroll', h == [1080, 1920], str(h))
    axe(pg, 'desktop 1920')
    check('desktop: no script errors', not errs, str(errs)); pg.close()

    # ---- signal path across the tracks
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.goto(P); pg.wait_for_timeout(1900)
    lit = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} .is-reached')].filter(e => !e.closest('{S}__progress')).length")
    linked = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} .is-linked')].map(e => e.id.replace('wbh-module_17-',''))")
    def pick(k): pg.click(I + k + '-btn'); pg.wait_for_timeout(60); r = (lit(), linked()); esc(); return r
    check('signal path: dark on load', lit() == 0 and linked() == [])
    r = pick('site-3'); check('path: Wireframing lights its track (3 cards, 2 links), its spoke, the record, Positioning’s spoke; rings Positioning', r == (8, ['step-2-btn']), str(r))
    r = pick('site-6'); check('path: Monitoring lights 6 cards, 5 links, the loop spoke, the record, Data’s spoke; rings Commercial Data', r == (14, ['step-4-btn']), str(r))
    lab = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__loop-label')).borderColor")
    r = pick('step-4'); check('path: Commercial Data lights 4 cards, 3 links, its spoke, the record, 2 website spokes; rings the two steps that use it', r == (11, ['site-2-btn', 'site-6-btn']), str(r))
    r = pick('step-1'); check('path: Diagnostic (no spoke) lights only its card', r == (1, []), str(r))
    r = pick('site-5'); check('path: Building (the record only) lights 5 cards, 4 links, spoke, record; rings nothing', r == (11, []), str(r))
    r = pick('hub'); check('path: the record lights itself and all 10 spokes', r == (11, []), str(r))
    r = pick('more-1'); check('path: an extra clears the path', r == (0, []), str(r))
    # pager and keyboard, per track
    pg.click(I + 'site-3-btn'); pg.click(f'{I}site-3 [data-ebh-go="1"]')
    check('pager: website Next opens Prototyping and keeps focus on Next', vis() == ['site-4'] and pg.evaluate("document.activeElement.getAttribute('data-ebh-go')") == '1')
    nm = pg.evaluate(f"document.querySelector('{I}site-4 [data-ebh-go=\"1\"]').textContent.replace(/\\s+/g,' ').trim()")
    check('pager: website pager names the next build step', 'Building' in nm, nm)
    check('pager: hidden at the ends of each track', pg.evaluate(f"""[document.querySelector('{I}step-1 [data-ebh-go="-1"]').hidden, document.querySelector('{I}step-5 [data-ebh-go="1"]').hidden,
        document.querySelector('{I}site-1 [data-ebh-go="-1"]').hidden, document.querySelector('{I}site-6 [data-ebh-go="1"]').hidden]""") == [True]*4)
    nodes = pg.evaluate(f"[document.querySelectorAll('{I}step-2 {S}__pnode').length, document.querySelectorAll('{I}site-2 {S}__pnode--num').length]")
    check('panel step track: 5 marks on Engine panels, 6 numbers on website panels', nodes == [5, 6], str(nodes))
    pb = pg.evaluate(f"(() => {{ const d = document.querySelector('{S}__detail').getBoundingClientRect(), p = document.querySelector('{I}site-4 {S}__pager-btn--next').getBoundingClientRect(); return p.bottom <= d.bottom + 1 && p.top >= d.top; }})()")
    check('pager: visible inside the popup without scrolling', pb)
    esc(); pg.keyboard.press('ArrowRight')
    check('keyboard: ArrowRight moves along the website track (Prototyping → Building)', vis() == ['site-5'] and modal())
    esc(); pg.keyboard.press('End'); check('keyboard: End stays on its own track (website step 6)', vis() == ['site-6'])
    esc(); pg.click(I + 'step-2-btn'); esc(); pg.keyboard.press('End'); check('keyboard: End on the Engine track goes to Step 5', vis() == ['step-5'])
    axe(pg, 'desktop after interaction'); esc(); pg.close()

    # ---- entrance + reduced motion
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.goto(P)
    armed = pg.evaluate(f"document.querySelector('{S}').classList.contains('website_blueprint_hero--armed')")
    pg.wait_for_timeout(1900)
    rest = pg.evaluate(f"""() => {{ const r = document.querySelector('{S}');
        return [r.className.includes('--armed') || r.className.includes('--play'), r.querySelectorAll('[data-ebh-enter]').length,
                [...r.querySelectorAll('*')].filter(e => e.offsetParent && getComputedStyle(e).opacity !== '1' && !e.closest('[hidden]')).length] }}""")
    check('entrance: armed on load, then rests exactly (no hooks left, everything opaque)', armed and rest == [False, 0, 0], f'armed={armed} rest={rest}'); pg.close()
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, reduced_motion='reduce'); pg = ctx.new_page(); pg.goto(P); pg.wait_for_timeout(60)
    tr = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__card')).transitionDuration")
    check('reduced motion: transitions off, entrance never armed', tr in ('0s', '0s, 0s') and not pg.evaluate(f"document.querySelector('{S}').className.includes('armed')"), tr)
    pg.hover(I + 'step-2-btn'); tf = pg.evaluate(f"getComputedStyle(document.querySelector('{I}step-2-btn')).transform")
    check('reduced motion: no hover lift', tf == 'none', tf); ctx.close()

    # ---- tablet 1024
    pg = b.new_page(viewport={'width': 1024, 'height': 768}); pg.goto(P); pg.wait_for_timeout(1600)
    vis = lambda: pg.evaluate(f"[...document.querySelectorAll('{S}__panel')].filter(p => !p.hidden).map(p => p.id.replace('wbh-module_17-',''))")
    zv = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].filter(z => !z.hidden).map(z => z.dataset.ebhZone)")
    check('tablet: tabs shown, Engine section only, Step 1 open', pg.evaluate(f"document.querySelector('{S}__views').hidden") is False and zv() == ['engine'] and vis() == ['step-1'], f'{zv()} {vis()}')
    pg.focus(I + 'tab-engine'); pg.keyboard.press('ArrowRight')
    check('tablet: ArrowRight moves to One record and opens its panel', zv() == ['record'] and vis() == ['hub'] and pg.evaluate("document.activeElement.id") == 'wbh-module_17-tab-record', f'{zv()} {vis()}')
    pg.keyboard.press('End'); check('tablet: End jumps to Website, first build step open', zv() == ['website'] and vis() == ['site-1'], f'{zv()} {vis()}')
    roles = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].map(z => z.getAttribute('role') + ':' + z.getAttribute('aria-labelledby'))")
    check('tablet: zones are tabpanels labelled by their tab', all(r.startswith('tabpanel:wbh-module_17-tab-') for r in roles), str(roles[:2]))
    check('tablet: no close button', not pg.is_visible(f'{S}__close'))
    ind = pg.evaluate(f"(() => {{ const i = document.querySelector('{S}__views-indicator').getBoundingClientRect(), t = document.querySelector('{I}tab-website').getBoundingClientRect(); return Math.abs(i.left - t.left) < 1 && Math.abs(i.width - t.width) < 1; }})()")
    pg.wait_for_timeout(400); check('tablet: sliding indicator sits under the selected tab', pg.evaluate(f"(() => {{ const i = document.querySelector('{S}__views-indicator').getBoundingClientRect(), t = document.querySelector('{I}tab-website').getBoundingClientRect(); return Math.abs(i.left - t.left) < 1; }})()"))
    pg.screenshot(path='/home/claude/website_test/1024-website.png')
    axe(pg, 'tablet 1024'); pg.close()

    # ---- phone 390
    pg = b.new_page(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True); pg.goto(P); pg.wait_for_timeout(1600)
    vis = lambda: pg.evaluate(f"[...document.querySelectorAll('{S}__panel')].filter(p => !p.hidden).map(p => p.id.replace('wbh-module_17-',''))")
    check('phone: nothing open on load, detail hidden', vis() == [] or not pg.is_visible(f'{S}__detail'))
    tabsw = pg.evaluate(f"[document.querySelector('{S}__views').scrollWidth, document.querySelector('{S}__views').clientWidth]")
    check('phone: three tabs fit without scrolling', tabsw[0] <= tabsw[1] + 1, str(tabsw))
    pg.tap(I + 'step-2-btn')
    inl = pg.evaluate(f"document.querySelector('{I}step-2-btn').nextElementSibling.className")
    check('phone: tapping Step 2 opens its detail directly under it', 'detail' in inl and vis() == ['step-2'], inl)
    pg.tap(I + 'step-2-btn'); check('phone: tapping it again closes it', not pg.is_visible(f'{S}__detail'))
    pg.tap(I + 'tab-website'); pg.wait_for_timeout(300); pg.tap(I + 'site-6-btn'); pg.wait_for_timeout(300)
    check('phone: website step opens inline and names the loop', vis() == ['site-6'] and pg.is_visible(f'{I}site-6 {S}__relation'))
    pg.screenshot(path='/home/claude/website_test/390-site6.png', full_page=True)
    tgt = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-item], {S}__view')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect()).filter(r => r.height < 44 || r.width < 44).length")
    check('phone: every target at least 44 x 44', tgt == 0, f'{tgt} small')
    check('phone: no sideways scroll with a panel open', pg.evaluate("document.documentElement.scrollWidth") == 390)
    axe(pg, 'phone 390'); pg.close()

    # ---- no JS: everything readable
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, java_script_enabled=False); pg = ctx.new_page(); pg.goto(NOJS); pg.wait_for_timeout(200)
    n = pg.evaluate(f"[document.querySelectorAll('{S}__panel').length, [...document.querySelectorAll('{S}__panel')].filter(p => p.offsetParent).length]")
    check('no JS desktop: every panel visible', n[0] == n[1] and n[0] == 15, str(n))   # 5 Engine + record + 6 website + 3 extras
    pg.screenshot(path='/home/claude/website_test/nojs-1920.png'); ctx.close()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, java_script_enabled=False); pg = ctx.new_page(); pg.goto(NOJS); pg.wait_for_timeout(200)
    z = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].filter(z => z.offsetParent).length")
    check('no JS phone: all three sections visible, tabs hidden', z == 3 and not pg.is_visible(f'{S}__views'), str(z)); ctx.close()
    b.close()
print('\n', len(fails), 'failure(s)')
