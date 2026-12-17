"""QA for engine_blueprint_hero: interaction, keyboard, no-JS, reduced motion, theme isolation, axe-core (WCAG 2.1 AA)."""
import json
from playwright.sync_api import sync_playwright
P = 'file:///home/claude/hero_test/preview.html'
NOJS = 'file:///home/claude/hero_test/preview-nojs.html'
AXE = open('/home/claude/axe/node_modules/axe-core/axe.min.js').read()
fails = []
def check(label, ok, extra=''):
    print(('PASS ' if ok else 'FAIL ') + label + (f'  {extra}' if extra else '')); (None if ok else fails.append(label))

def axe(pg, label):
    pg.wait_for_timeout(700)   # let one-shot transitions (0.3s) and the signal path finish before measuring contrast
    pg.add_script_tag(content=AXE)
    r = pg.evaluate("""async () => { const r = await axe.run(document.querySelector('.engine_blueprint_hero'),
        {runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']}});
        return r.violations.map(v => v.id + ' (' + v.nodes.length + '): ' + v.nodes.slice(0,2).map(n => n.target.join(' ')).join(' | ')); }""")
    check(f'axe WCAG 2.1 AA, {label}', not r, '; '.join(r[:4]))

S = '.engine_blueprint_hero'
with sync_playwright() as p:
    b = p.chromium.launch()

    # ---- desktop 1920: popup model (nothing selected on load; selection opens a modal <dialog>; closing keeps the selection)
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(P); pg.wait_for_timeout(1600)
    vis = lambda: pg.evaluate(f"[...document.querySelectorAll('{S}__panel')].filter(p => !p.hidden).map(p => p.id)")
    modal = lambda: pg.evaluate(f"document.querySelector('{S}__detail').matches(':modal')")
    exp = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} [aria-expanded=true]')].map(b=>b.id)")
    sel = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} .is-selected')].map(b=>b.id)")
    check('desktop: nothing selected on load, popup closed', exp() == [] and not modal(), str(exp()))
    pg.click('#ebh-module_17-step-3-btn')
    check('desktop: click Step 3 opens the popup with only its panel', modal() and vis() == ['ebh-module_17-step-3'], str(vis()))
    check('desktop: aria-expanded follows the open popup', exp() == ['ebh-module_17-step-3-btn'])
    name = pg.evaluate(f"document.querySelector('{S}__detail').getAttribute('aria-label')")
    check('desktop: popup is named by the panel title', name == 'Commercial Systems', name)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    check('desktop: Esc closes the popup', not modal())
    check('desktop: closing keeps the card selected, collapsed, and focused', sel() == ['ebh-module_17-step-3-btn'] and exp() == [] and pg.evaluate("document.activeElement.id") == 'ebh-module_17-step-3-btn', f'{sel()} {exp()}')
    pg.click('#ebh-module_17-step-3-btn'); check('desktop: clicking the selected card reopens the popup', modal())
    pg.click(f'{S}__close'); pg.wait_for_timeout(100); check('desktop: close button closes the popup', not modal())
    pg.click('#ebh-module_17-history-4-btn'); check('desktop: history card opens its panel (2013)', modal() and vis() == ['ebh-module_17-history-4'])
    pg.mouse.click(10, 10); pg.wait_for_timeout(100); check('desktop: backdrop click closes the popup', not modal())
    pg.click('#ebh-module_17-context-2-btn'); check('desktop: focus card opens its panel', vis() == ['ebh-module_17-context-2'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    # keyboard: Tab to Step 2 and press Enter
    pg.focus('#ebh-module_17-step-1-btn'); pg.keyboard.press('Tab'); pg.keyboard.press('Enter')
    check('desktop: keyboard Tab + Enter opens Step 2', modal() and vis() == ['ebh-module_17-step-2'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.keyboard.press('Tab'); pg.keyboard.press(' ')
    check('desktop: keyboard Space opens Step 3', modal() and vis() == ['ebh-module_17-step-3'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    ring = pg.evaluate("getComputedStyle(document.activeElement).outlineStyle + ' ' + getComputedStyle(document.activeElement).outlineWidth")
    check('desktop: visible focus ring on cards', ring.startswith('solid 3px'), ring)
    check('desktop: section tabs hidden', pg.evaluate(f"document.querySelector('{S}__views').hidden") is True)
    pg.click('#ebh-module_17-step-1-btn')
    # theme isolation: the hostile theme paints buttons red/uppercase, links blue
    st = pg.evaluate(f"""() => {{ const c = document.querySelector('#ebh-module_17-step-1-btn'), a = document.querySelector('{S}__panel:not([hidden]) a') ;
        const cs = getComputedStyle(c); return [cs.textTransform, cs.backgroundColor, cs.borderRadius, a ? getComputedStyle(a).color : 'none'] }}""")
    check('theme isolation: hostile button/link styles do not leak', st[0] == 'none' and st[2] == '7px' and st[3] in ('rgb(0, 66, 108)', 'none'), str(st))
    pg.hover(f'{S}__panel:not([hidden]) a'); col = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__panel:not([hidden]) a')).color")
    check('theme isolation: link stays navy on hover', col == 'rgb(0, 66, 108)', col)
    axe(pg, 'desktop 1920 popup open')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    h = pg.evaluate("[document.querySelector('.engine_blueprint_hero').getBoundingClientRect().height, document.documentElement.scrollWidth]")
    check('desktop: fills the viewport exactly, no sideways scroll', h == [1080, 1920], str(h))
    axe(pg, 'desktop 1920')
    check('desktop: no script errors', not errs, str(errs)); pg.close()

    # ---- tablet 1024
    pg = b.new_page(viewport={'width': 1024, 'height': 768}); pg.goto(P); pg.wait_for_timeout(1600)
    zv = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].filter(z => !z.hidden).map(z => z.dataset.ebhZone)")
    check('tablet: tabs shown, Engine section only', pg.evaluate(f"document.querySelector('{S}__views').hidden") is False and zv() == ['engine'], str(zv()))
    pg.focus('#ebh-module_17-tab-engine'); pg.keyboard.press('ArrowLeft')
    check('tablet: ArrowLeft moves to Context and shows it', zv() == ['context'] and pg.evaluate("document.activeElement.id") == 'ebh-module_17-tab-context')
    check('tablet: detail follows into the section (first context card)', vis() == ['ebh-module_17-context-1'], str(vis()))
    pg.keyboard.press('End'); check('tablet: End jumps to History', zv() == ['history'])
    roles = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].map(z => z.getAttribute('role') + ':' + z.getAttribute('aria-labelledby'))")
    check('tablet: zones are tabpanels labelled by their tab', all(r.startswith('tabpanel:ebh-module_17-tab-') for r in roles), str(roles[:2]))
    pg.click('#ebh-module_17-tab-outcomes'); check('tablet: Outcomes view hides the detail', not pg.is_visible(f'{S}__detail-slot'))
    pg.click('#ebh-module_17-tab-engine')
    axe(pg, 'tablet 1024'); pg.close()

    # ---- phone 390
    pg = b.new_page(viewport={'width': 390, 'height': 844}, has_touch=True, is_mobile=True); pg.goto(P); pg.wait_for_timeout(1600)
    check('phone: nothing open on load, detail hidden', vis() == [] or not pg.is_visible(f'{S}__detail'))
    tabsw = pg.evaluate(f"[document.querySelector('{S}__views').scrollWidth, document.querySelector('{S}__views').clientWidth]")
    check('phone: four tabs fit without scrolling', tabsw[0] <= tabsw[1] + 1, str(tabsw))
    pg.tap('#ebh-module_17-step-2-btn')
    inl = pg.evaluate(f"document.querySelector('#ebh-module_17-step-2-btn').nextElementSibling.className")
    check('phone: tapping Step 2 opens its detail directly under it', 'detail' in inl and vis() == ['ebh-module_17-step-2'], inl)
    pg.screenshot(path='/home/claude/hero_test/390x844-step2-open.png')
    pg.tap('#ebh-module_17-step-2-btn'); check('phone: tapping it again closes it', not pg.is_visible(f'{S}__detail'))
    tgt = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-item], {S}__view')].filter(e => e.offsetParent).map(e => e.getBoundingClientRect()).filter(r => r.height < 44 || r.width < 44).length")
    check('phone: every target at least 44 x 44', tgt == 0, f'{tgt} small')
    pg.tap('#ebh-module_17-tab-history'); pg.tap('#ebh-module_17-history-1-btn'); pg.screenshot(path='/home/claude/hero_test/390x844-history-open.png')
    check('phone: no sideways scroll with a panel open', pg.evaluate("document.documentElement.scrollWidth") == 390)
    axe(pg, 'phone 390'); pg.close()

    # ---- no JS: everything readable
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, java_script_enabled=False); pg = ctx.new_page(); pg.goto(NOJS); pg.wait_for_timeout(200)
    n = pg.evaluate(f"[document.querySelectorAll('{S}__panel').length, [...document.querySelectorAll('{S}__panel')].filter(p => p.offsetParent).length]")
    check('no JS desktop: every panel visible', n[0] == n[1] and n[0] == 18, str(n))   # 3 context + 5 steps + 2 around the Engine + 8 history
    pg.screenshot(path='/home/claude/hero_test/nojs-1920.png'); ctx.close()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, java_script_enabled=False); pg = ctx.new_page(); pg.goto(NOJS); pg.wait_for_timeout(200)
    z = pg.evaluate(f"[...document.querySelectorAll('{S} [data-ebh-zone]')].filter(z => z.offsetParent).length")
    check('no JS phone: all four sections visible, tabs hidden', z == 4 and not pg.is_visible(f'{S}__views'), str(z)); ctx.close()

    # ---- reduced motion
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, reduced_motion='reduce'); pg = ctx.new_page(); pg.goto(P); pg.wait_for_timeout(1600)
    tr = pg.evaluate(f"getComputedStyle(document.querySelector('{S}__card')).transitionDuration")
    check('reduced motion: transitions off', tr in ('0s', '0s, 0s'), tr); ctx.close()

    # ---- motion + new interactions (desktop)
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}); pg.goto(P)
    armed = pg.evaluate(f"document.querySelector('{S}').classList.contains('engine_blueprint_hero--armed')")
    pg.wait_for_timeout(1800)
    rest = pg.evaluate(f"""() => {{ const r = document.querySelector('{S}');
        return [r.className.includes('--armed') || r.className.includes('--play'), r.querySelectorAll('[data-ebh-enter]').length,
                [...r.querySelectorAll('*')].filter(e => e.offsetParent && getComputedStyle(e).opacity !== '1' && !e.closest('[hidden]')).length] }}""")
    check('entrance: armed on load, then rests exactly (no hooks left, everything opaque)', armed and rest == [False, 0, 0], f'armed={armed} rest={rest}')
    lit = lambda: pg.evaluate(f"[...document.querySelectorAll('{S} .is-reached')].filter(e => !e.closest('{S}__progress')).length")
    check('signal path: dark on load (nothing selected on desktop)', lit() == 0, str(lit()))
    pg.click('#ebh-module_17-step-5-btn'); pg.wait_for_timeout(50)
    check('signal path: Step 5 lights flow, 5 cards, 4 links, fan, 3 outcomes', lit() == 14, str(lit()))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.click('#ebh-module_17-history-5-btn'); pg.wait_for_timeout(50); check('signal path: history 2018 lights the 4 links up to it', lit() == 4, str(lit()))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    check('history: closing keeps the milestone selected and the timeline lit', pg.evaluate(f"document.querySelectorAll('{S}__card--moment.is-selected').length") == 1 and lit() == 4)
    pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(60)
    check('history: ArrowRight opens the next milestone in the popup', vis() == ['ebh-module_17-history-6'] and modal())
    nx = pg.evaluate("document.querySelector('#ebh-module_17-history-6 [data-ebh-go=\"1\"]').textContent.replace(/\\s+/g,' ').trim()")
    check('history: pager names the next milestone', nx.startswith('Next 2023'), nx)
    pg.click('#ebh-module_17-history-6 [data-ebh-go="1"]'); pg.wait_for_timeout(60); check('history: pager Next opens 2023', vis() == ['ebh-module_17-history-7'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.click('#ebh-module_17-history-8-btn'); check('history: last milestone hides Next', pg.evaluate("document.querySelector('#ebh-module_17-history-8 [data-ebh-go=\"1\"]').hidden") is True)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.click('#ebh-module_17-context-2-btn'); check('signal path: the problem box lights only its flow', lit() == 1, str(lit()))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.click('#ebh-module_17-step-2-btn'); pg.keyboard.press('Escape'); pg.wait_for_timeout(100); pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(60)
    check('keyboard: ArrowRight (popup closed) moves to and opens Step 3', vis() == ['ebh-module_17-step-3'] and pg.evaluate(f"document.querySelector('{S}__detail').matches(':modal')"), f"{vis()} {pg.evaluate('document.activeElement.id')}")
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100); pg.keyboard.press('End'); check('keyboard: End jumps to Step 5', vis() == ['ebh-module_17-step-5'])
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    nxt = f'#ebh-module_17-step-3 [data-ebh-go="1"]'
    pg.click('#ebh-module_17-step-3-btn'); pg.click(nxt)
    check('pager: Next opens Step 4 and keeps focus on Next', vis() == ['ebh-module_17-step-4'] and pg.evaluate("document.activeElement.getAttribute('data-ebh-go')") == '1')
    nm = pg.evaluate(f"document.querySelector('#ebh-module_17-step-4 [data-ebh-go=\"1\"]').textContent.replace(/\\s+/g,' ').trim()")
    check('pager: button names the step it goes to', 'Market Amplification' in nm, nm)
    check('pager: hidden at the ends', pg.evaluate(f"[document.querySelector('#ebh-module_17-step-1 [data-ebh-go=\"-1\"]').hidden, document.querySelector('#ebh-module_17-step-5 [data-ebh-go=\"1\"]').hidden]") == [True, True])
    pb = pg.evaluate(f"(() => {{ const d = document.querySelector('{S}__detail').getBoundingClientRect(), p = document.querySelector('#ebh-module_17-step-4 .engine_blueprint_hero__pager-btn--next').getBoundingClientRect(); return p.bottom <= d.bottom + 1 && p.top >= d.top; }})()")
    check('pager: visible inside the detail panel without scrolling', pb)
    axe(pg, 'desktop after interaction'); pg.close()
    pg = b.new_page(viewport={'width': 1024, 'height': 768}); pg.goto(P); pg.wait_for_timeout(1600)
    ind = pg.evaluate(f"(() => {{ const i = document.querySelector('{S}__views-indicator').getBoundingClientRect(), t = document.querySelector('#ebh-module_17-tab-engine').getBoundingClientRect(); return Math.abs(i.left - t.left) < 1 && Math.abs(i.width - t.width) < 1; }})()")
    check('tablet: sliding indicator sits under the selected tab', ind)
    pg.click('#ebh-module_17-tab-outcomes'); pg.wait_for_timeout(450)
    ind = pg.evaluate(f"(() => {{ const i = document.querySelector('{S}__views-indicator').getBoundingClientRect(), t = document.querySelector('#ebh-module_17-tab-outcomes').getBoundingClientRect(); return Math.abs(i.left - t.left) < 1; }})()")
    check('tablet: indicator slides to the new tab', ind); pg.close()
    ctx = b.new_context(viewport={'width': 1920, 'height': 1080}, reduced_motion='reduce'); pg = ctx.new_page(); pg.goto(P); pg.wait_for_timeout(30)
    check('reduced motion: entrance never armed; nothing selected on desktop', not pg.evaluate(f"document.querySelector('{S}').className.includes('armed')") and vis() == [])
    pg.hover('#ebh-module_17-step-2-btn'); tf = pg.evaluate("getComputedStyle(document.querySelector('#ebh-module_17-step-2-btn')).transform")
    check('reduced motion: no hover lift', tf == 'none', tf); ctx.close()
    b.close()
print('\n', len(fails), 'failure(s)')
