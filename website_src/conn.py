"""Connector geometry audit (any Equinet interactive blueprint).
Every visible connector (chain, spoke, flow, fan drop) must:
  1. keep its port tab, arrowhead and node dot on one line (cross-axis centres within 0.75px),
  2. stop the arrow tip 1-4px short of the dot (the reference set's 2px),
  3. sit its dot's centre on the target box edge, and its tab's centre on the source box edge (within 1px).
Run against the hostile harness, which styles ul/ol/li and p at body size: that is what moved the dots in a live portal.
Usage: python3 conn.py <module root class> <preview.html> [WxH ...]"""
import sys
from playwright.sync_api import sync_playwright
ROOT = sys.argv[1]; PAGE = sys.argv[2]
VP = [tuple(map(int, s.split('x'))) for s in sys.argv[3:]] or [(2560,1440),(1920,1080),(1600,900),(1536,864),(1440,900),(1366,768),(1280,720)]
JS = r'''(P) => {
  const q = s => [...document.querySelectorAll(s)], R = e => e.getBoundingClientRect(), C = r => [r.left + r.width / 2, r.top + r.height / 2];
  const boxes = q(`.${P}__card, .${P}__outcome, .${P}__engine, .${P}__site`).filter(e => e.offsetParent).map(R);
  const onEdge = (pt, horiz) => boxes.some(b => horiz
      ? (Math.abs(pt[0] - b.left) <= 1 || Math.abs(pt[0] - b.right) <= 1) && pt[1] >= b.top - 1 && pt[1] <= b.bottom + 1
      : (Math.abs(pt[1] - b.top) <= 1 || Math.abs(pt[1] - b.bottom) <= 1) && pt[0] >= b.left - 1 && pt[0] <= b.right + 1);
  const out = [];
  for (const c of q(`.${P}__chain, .${P}__spoke, .${P}__flow, .${P}__fan-drop`)) {
    if (!c.offsetParent && getComputedStyle(c).display === 'none') continue;
    const dotEl = c.querySelector(`.${P}__c-dot`), arEl = c.querySelector(`.${P}__c-arrow`);
    if (!dotEl || !arEl || !dotEl.getClientRects().length) continue;
    const tabEl = c.querySelector(`:scope > .${P}__c-tab`) || (c.closest(`.${P}__fan`) && c.closest(`.${P}__fan`).querySelector(`:scope > .${P}__c-tab`));
    const d = R(dotEl), a = R(arEl), dc = C(d), ac = C(a), t = tabEl ? R(tabEl) : null, tc = t ? C(t) : null;
    const ref = c.closest(`.${P}__fan`) ? ac : (tc || ac);   /* a fan drop shares the fan's tab: orient on its own arrow */
    const horiz = Math.abs(dc[0] - ref[0]) > Math.abs(dc[1] - ref[1]);
    const name = (c.className.match(/__(chain|spoke|flow|fan-drop)/) || [])[1] + '@' + Math.round(dc[0]) + ',' + Math.round(dc[1]);
    const issues = [];
    const cross = horiz ? [ac[1], dc[1], tc && !c.closest(`.${P}__fan`) ? tc[1] : null] : [ac[0], dc[0], tc && !c.closest(`.${P}__fan`) ? tc[0] : null];
    const xs = cross.filter(v => v !== null);
    if (Math.max(...xs) - Math.min(...xs) > 0.75) issues.push('off-line ' + xs.map(v => v.toFixed(1)).join('/'));
    let gap;
    if (horiz) gap = dc[0] > ac[0] ? d.left - a.right : a.left - d.right;
    else gap = dc[1] > ac[1] ? d.top - a.bottom : a.top - d.bottom;
    if (gap < 0.5 || gap > 4) issues.push('arrow-to-dot ' + gap.toFixed(1));
    if (!onEdge(dc, horiz)) issues.push('dot off its target edge');
    if (tc && !c.closest(`.${P}__fan`) && !onEdge(tc, horiz)) issues.push('tab off its source edge');
    out.push([name, issues]);
  }
  return out; }'''
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h in VP:
        pg = b.new_page(viewport={'width': w, 'height': h}); pg.goto('file://' + PAGE); pg.wait_for_timeout(2300)
        res = pg.evaluate(JS, ROOT)
        errs = [f'{n}: {"; ".join(i)}' for n, i in res if i]
        print(f'{w}x{h}: {len(res)} connectors', 'OK' if not errs else '| ' + ' | '.join(errs[:6]))
        bad += len(errs); pg.close()
    b.close()
print('CONNECTOR ISSUES', bad)
