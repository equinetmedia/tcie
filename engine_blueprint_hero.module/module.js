/* engine_blueprint_hero — interactive behaviour and motion, scoped to each module root.

   Interaction
   - Every card with [data-ebh-item] is a <button aria-expanded aria-controls> for one panel in the detail region.
     Selecting one shows its panel (one open at a time).
   - Signal path: selecting a step lights the route through the Engine (problem → earlier steps → this step, and into
     the outcomes from the last step). It reports where you are; nothing loops.
   - Step panels get a progress bar and Previous / Next buttons; arrow keys move between step cards.
   - >= 1280px: the blueprint, every section visible, the default step open on load.
   - 768–1279px: section tabs (tablist, arrow keys, sliding indicator); the detail sits beside the section.
   - <= 767px: same tabs; the detail opens directly under the tapped card; tap again to close.

   Motion (design-system rules: plays once, ground → cards → lines, accent last, stagger <= 480ms in total, token
   durations only, nothing hidden without JS, nothing animated under prefers-reduced-motion).
   Without JavaScript nothing is hidden: every section and every panel stays readable. */
(function () {
  'use strict';

  var ROOT = '.engine_blueprint_hero';
  var P = 'engine_blueprint_hero';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  function $$(root, sel) { return Array.prototype.slice.call(root.querySelectorAll(sel)); }
  function cssMs(el, prop, fallback) {
    var v = getComputedStyle(el).getPropertyValue(prop).trim();
    if (!v) return fallback;
    return v.indexOf('ms') > -1 ? parseFloat(v) : parseFloat(v) * 1000;
  }

  function init(root) {
    if (root.getAttribute('data-ebh-ready')) return;
    root.setAttribute('data-ebh-ready', 'true');

    var uid = root.id;
    var items = $$(root, '[data-ebh-item]');
    var steps = $$(root, '.' + P + '__card--step');
    var stepLis = $$(root, '.' + P + '__step');
    var detail = root.querySelector('.' + P + '__detail');
    var slot = root.querySelector('.' + P + '__detail-slot');
    var prompt = root.querySelector('.' + P + '__detail-prompt');
    var viewBar = root.querySelector('.' + P + '__views');
    var tabs = $$(root, '[data-ebh-view]');
    var zones = {};
    $$(root, '[data-ebh-zone]').forEach(function (z) { zones[z.getAttribute('data-ebh-zone')] = z; });
    if (!items.length || !detail || !slot) return;

    var wide = window.matchMedia('(min-width: 1280px)');
    var phone = window.matchMedia('(max-width: 767px)');
    var current = null;
    var view = 'engine';
    var defaultBtn = (function () {
      var id = root.getAttribute('data-ebh-default');
      return id ? document.getElementById(id + '-btn') : null;
    })();
    var stagger = cssMs(root, '--equinet-motion-stagger', 60);

    root.classList.add(P + '--enhanced');

    /* ---------------------------------------------------------------- step panels: progress + pager */
    var tpl = root.querySelector('.' + P + '__pager-tpl');
    steps.forEach(function (btn, i) {
      var panel = panelFor(btn);
      if (!panel) return;
      /* step track: the five service marks joined by a line. Steps already passed are orange, this step is ringed */
      var head = panel.querySelector('.' + P + '__panel-head');
      var bar = document.createElement('div');
      bar.className = P + '__progress';
      bar.setAttribute('aria-hidden', 'true');
      for (var s = 0; s < steps.length; s++) {
        if (s > 0) {
          var ln = document.createElement('span');
          ln.className = P + '__pline' + (s <= i ? ' is-reached' : '');
          ln.style.setProperty('--' + P + '-d', ((s - 1) * stagger) + 'ms');
          bar.appendChild(ln);
        }
        var node = document.createElement('span');
        node.className = P + '__pnode' + (s < i ? ' is-reached' : '') + (s === i ? ' is-current' : '');
        node.style.setProperty('--' + P + '-d', (s * stagger) + 'ms');
        var mk = steps[s].querySelector('.' + P + '__badge svg');
        if (mk) node.appendChild(mk.cloneNode(true));
        bar.appendChild(node);
      }
      if (head) head.insertAdjacentElement('afterend', bar);
      if (!tpl || !tpl.content) return;
      var pager = tpl.content.firstElementChild.cloneNode(true);
      var prev = pager.querySelector('[data-ebh-go="-1"]');
      var next = pager.querySelector('[data-ebh-go="1"]');
      [[prev, i - 1], [next, i + 1]].forEach(function (pair) {
        var b = pair[0], j = pair[1];
        if (!b) return;
        if (j < 0 || j >= steps.length) { b.hidden = true; return; }
        var name = steps[j].querySelector('.' + P + '__name').textContent.replace(/^Step \d+:\s*/, '');
        /* visible: "Next / Step 4". Accessible name reads "Next Step 4, <title>": it contains the visible text */
        var pn = b.querySelector('.' + P + '__pager-name');
        pn.textContent = ' Step ' + (j + 1);
        var srn = document.createElement('span'); srn.className = P + '__sr'; srn.textContent = ', ' + name;
        pn.appendChild(srn);
        b.addEventListener('click', function () {
          var dir = parseInt(b.getAttribute('data-ebh-go'), 10);
          select(steps[j]);
          /* keep the keyboard where it was: the same pager button in the new panel, else the step card */
          var nb = panelFor(steps[j]).querySelector('[data-ebh-go="' + dir + '"]:not([hidden])');
          (nb || steps[j]).focus({ preventScroll: true });
        });
      });
      panel.appendChild(pager);
    });

    function panelFor(btn) { return document.getElementById(btn.getAttribute('aria-controls')); }

    /* ---------------------------------------------------------------- signal path */
    var flow = root.querySelector('.' + P + '__flow');
    var fan = root.querySelector('.' + P + '__fan');
    var outcomes = $$(root, '.' + P + '__outcome');
    var lit = [];
    function light(el, delay) {
      if (!el) return;
      el.style.setProperty('--' + P + '-d', delay + 'ms');
      el.classList.add('is-reached');
      lit.push(el);
    }
    function paintPath(btn) {
      lit.forEach(function (el) { el.classList.remove('is-reached'); });
      lit = [];
      if (!btn) return;
      var k = steps.indexOf(btn);
      var gap = stagger * 2;                       /* 120ms between hops: one signal travelling, not a strobe */
      if (k > -1) {
        light(flow, 0);
        for (var i = 0; i <= k; i++) {
          light(steps[i], (i + 1) * gap);
          if (i < k) light(stepLis[i].querySelector('.' + P + '__chain'), (i + 1) * gap);
        }
        if (k === steps.length - 1) {
          light(fan, (k + 2) * gap);
          outcomes.forEach(function (o) { light(o, (k + 3) * gap); });
        }
        return;
      }
      var li = btn.closest('.' + P + '__context-item');
      if (li) {
        if (li.classList.contains(P + '__context-item--problem')) light(flow, 0);
        else light(li.querySelector('.' + P + '__dotted'), 0);
      }
    }

    /* ---------------------------------------------------------------- selection */
    function place() {
      if (phone.matches && current) {
        if (current.nextElementSibling !== detail) current.insertAdjacentElement('afterend', detail);
      } else if (detail.parentNode !== slot) {
        slot.appendChild(detail);
      }
    }

    function enter(el, cls) {
      if (!el || reduce.matches) return;
      el.classList.remove(cls);
      void el.offsetWidth;                         /* restart the one-shot keyframe */
      el.classList.add(cls);
    }

    function select(btn, opts) {
      opts = opts || {};
      var changed = btn !== current;
      current = btn || null;
      items.forEach(function (b) {
        var on = b === current;
        b.setAttribute('aria-expanded', on ? 'true' : 'false');
        var p = panelFor(b);
        if (p) {
          p.hidden = !on;
          if (on && changed && !opts.quiet) enter(p, 'is-entering');
        }
      });
      if (prompt) prompt.hidden = !!current;
      root.classList.toggle(P + '--has-selection', !!current);
      place();
      if (!opts.noPath) paintPath(current);
      if (!opts.noPath && typeof linkSoon === 'function' && !root.classList.contains(P + '--armed')) linkSoon(changed && !opts.quiet);
      if (phone.matches && current && changed && !opts.quiet) {
        enter(detail, 'is-entering');
        var r = detail.getBoundingClientRect();
        if (r.bottom > window.innerHeight || r.top < 0) {
          detail.scrollIntoView({ block: 'nearest', behavior: reduce.matches ? 'auto' : 'smooth' });
        }
      }
    }

    function zoneOf(btn) {
      for (var k in zones) { if (zones[k].contains(btn)) return k; }
      return null;
    }
    function firstIn(zoneName) {
      var z = zones[zoneName];
      return z ? z.querySelector('[data-ebh-item]') : null;
    }

    /* ---------------------------------------------------------------- section tabs + sliding indicator */
    var indicator = null;
    if (viewBar) {
      indicator = document.createElement('span');
      indicator.className = P + '__views-indicator';
      indicator.setAttribute('aria-hidden', 'true');
      viewBar.insertBefore(indicator, viewBar.firstChild);
      viewBar.classList.add(P + '__views--sliding');
    }
    function moveIndicator() {
      if (!indicator || viewBar.hidden) return;
      var on = viewBar.querySelector('[aria-selected="true"]');
      if (!on) return;
      indicator.style.width = on.offsetWidth + 'px';
      indicator.style.height = on.offsetHeight + 'px';
      indicator.style.transform = 'translate(' + on.offsetLeft + 'px, ' + on.offsetTop + 'px)';
    }

    function setView(name, moveFocus) {
      if (!zones[name]) return;
      var changed = name !== view;
      view = name;
      root.setAttribute('data-ebh-view', name);
      tabs.forEach(function (t) {
        var on = t.getAttribute('data-ebh-view') === name;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        if (on && moveFocus) t.focus();
      });
      applyMode();
      moveIndicator();
      if (changed) enter(zones[name], 'is-entering');
      if (!wide.matches && current && zoneOf(current) !== name) {
        if (phone.matches) select(null);
        else select(name === 'engine' && defaultBtn ? defaultBtn : firstIn(name));
      } else if (!wide.matches && !current && !phone.matches) {
        select(name === 'engine' && defaultBtn ? defaultBtn : firstIn(name));
      }
    }

    function applyMode() {
      var explorer = !wide.matches;
      if (viewBar) viewBar.hidden = !explorer || !tabs.length;
      Object.keys(zones).forEach(function (k) {
        var z = zones[k];
        if (explorer && tabs.length) {
          z.setAttribute('role', 'tabpanel');
          z.setAttribute('aria-labelledby', uid + '-tab-' + k);
          z.removeAttribute('aria-label');
          z.hidden = k !== view;
        } else {
          z.setAttribute('role', 'group');
          z.removeAttribute('aria-labelledby');
          z.setAttribute('aria-label', z.getAttribute('data-ebh-label') || k);
          z.hidden = false;
        }
      });
      place();
    }

    /* ---------------------------------------------------------------- events */
    items.forEach(function (b) {
      b.addEventListener('click', function () {
        if (b === current && phone.matches) { select(null); b.focus(); return; }
        select(b);
      });
    });

    /* arrow keys move between step cards (Left/Up = previous, Right/Down = next, Home/End) */
    steps.forEach(function (b, i) {
      b.addEventListener('keydown', function (e) {
        var j = null, n = steps.length;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') j = Math.min(i + 1, n - 1);
        else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') j = Math.max(i - 1, 0);
        else if (e.key === 'Home') j = 0;
        else if (e.key === 'End') j = n - 1;
        if (j === null || j === i) return;
        e.preventDefault();
        select(steps[j]);
        steps[j].focus();
      });
    });

    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { setView(t.getAttribute('data-ebh-view'), false); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length, j = null;
        if (e.key === 'ArrowRight') j = (i + 1) % n;
        else if (e.key === 'ArrowLeft') j = (i - 1 + n) % n;
        else if (e.key === 'Home') j = 0;
        else if (e.key === 'End') j = n - 1;
        if (j === null) return;
        e.preventDefault();
        setView(tabs[j].getAttribute('data-ebh-view'), true);
      });
    });

    function onBreakpoint() {
      applyMode();
      moveIndicator();
      if (wide.matches && !current) select(defaultBtn, { quiet: true });
      else if (phone.matches) place();
      else if (!current) select(view === 'engine' && defaultBtn ? defaultBtn : firstIn(view), { quiet: true });
    }
    [wide, phone].forEach(function (mq) {
      if (mq.addEventListener) mq.addEventListener('change', onBreakpoint);
      else if (mq.addListener) mq.addListener(onBreakpoint);
    });
    window.addEventListener('resize', moveIndicator);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(moveIndicator);   /* tab widths change once the web font lands */
    if (viewBar && 'ResizeObserver' in window) new ResizeObserver(moveIndicator).observe(viewBar);


    /* ---------------------------------------------------------------- flow line: selected card → detail panel (desktop)
       A prototype-style connector: dot on the selected card, orthogonal route with rounded corners through the free
       channels between cards, arrowhead into the detail panel. Decorative (aria-hidden); redrawn on selection and resize. */
    var frame = root.querySelector('.' + P + '__frame');
    var board = root.querySelector('.' + P + '__board');
    var side = root.querySelector('.' + P + '__side');
    var engineBox = root.querySelector('.' + P + '__engine');
    var linkSvg = null, linkTimers = [];
    var flowLineOn = root.getAttribute('data-ebh-flowline') !== 'false';   /* editor toggle (Styles tab) */
    var NS = 'http://www.w3.org/2000/svg';
    function mk(tag, cls) { var e = document.createElementNS(NS, tag); e.setAttribute('class', P + '__' + cls); return e; }
    function clearLink() {
      linkTimers.forEach(clearTimeout); linkTimers = [];
      if (linkSvg) { while (linkSvg.firstChild) linkSvg.removeChild(linkSvg.firstChild); }
    }
    function roundedD(pts, r) {
      var d = 'M' + pts[0][0] + ' ' + pts[0][1];
      for (var i = 1; i < pts.length - 1; i++) {
        var a = pts[i - 1], b = pts[i], c = pts[i + 1];
        var l1 = Math.hypot(b[0] - a[0], b[1] - a[1]), l2 = Math.hypot(c[0] - b[0], c[1] - b[1]);
        var rr = Math.min(r, l1 / 2, l2 / 2);
        var p = [b[0] - (b[0] - a[0]) / l1 * rr, b[1] - (b[1] - a[1]) / l1 * rr];
        var q = [b[0] + (c[0] - b[0]) / l2 * rr, b[1] + (c[1] - b[1]) / l2 * rr];
        d += ' L' + p[0] + ' ' + p[1] + ' Q' + b[0] + ' ' + b[1] + ' ' + q[0] + ' ' + q[1];
      }
      var z = pts[pts.length - 1];
      return d + ' L' + z[0] + ' ' + z[1];
    }
    function tidy(pts) {                                   /* drop repeated and collinear points */
      var out = [];
      pts.forEach(function (p) {
        var n = out.length;
        if (n && Math.abs(out[n - 1][0] - p[0]) < 0.5 && Math.abs(out[n - 1][1] - p[1]) < 0.5) return;
        if (n > 1) {
          var a = out[n - 2], b = out[n - 1];
          if ((Math.abs(a[0] - b[0]) < 0.5 && Math.abs(b[0] - p[0]) < 0.5) || (Math.abs(a[1] - b[1]) < 0.5 && Math.abs(b[1] - p[1]) < 0.5)) out.pop();
        }
        out.push(p);
      });
      return out;
    }
    function drawLink(animate) {
      if (!flowLineOn || !frame || !board || !side) return;
      if (!linkSvg) {
        linkSvg = document.createElementNS(NS, 'svg');
        linkSvg.setAttribute('class', P + '__link');
        linkSvg.setAttribute('aria-hidden', 'true');
        linkSvg.setAttribute('focusable', 'false');
        frame.appendChild(linkSvg);
      }
      clearLink();
      var panel = detail.querySelector('.' + P + '__panel:not([hidden])');
      if (!wide.matches || !current || !panel || detail.offsetParent === null) return;
      var fr = frame.getBoundingClientRect();
      function R(el) {
        var r = el.getBoundingClientRect();
        return { l: r.left - fr.left, r: r.right - fr.left, t: r.top - fr.top, b: r.bottom - fr.top, w: r.width, h: r.height };
      }
      var em = parseFloat(getComputedStyle(frame).fontSize) || 16;
      var c = R(current), dt = R(detail), bd = R(board), sd = R(side);
      var tile = panel.querySelector('.' + P + '__panel-tile');
      var dy = tile ? (R(tile).t + R(tile).b) / 2 : dt.t + 2.5 * em;
      var xg = (bd.r + sd.l) / 2;                          /* the gutter between the blueprint and the side column */
      var pts, dir = [1, 0];
      if (side.contains(current)) {                        /* Behind the Engine: leave by the nearer side edge */
        var left = (c.l + c.r) / 2 < (sd.l + sd.r) / 2, cy = (c.t + c.b) / 2;
        if (left) { pts = [[c.l, cy], [xg, cy], [xg, dy], [dt.l, dy]]; }
        else { var xr = Math.min(dt.r + 0.9 * em, fr.width - 0.5 * em); pts = [[c.r, cy], [xr, cy], [xr, dy], [dt.r, dy]]; dir = [-1, 0]; }
      } else if (c.r >= bd.r - 4) {                        /* touching the gutter: straight out of the right edge */
        pts = [[c.r, (c.t + c.b) / 2], [xg, (c.t + c.b) / 2], [xg, dy], [dt.l, dy]];
      } else {                                             /* leave from the bottom edge into the channel below */
        var below = Infinity;
        $$(root, '.' + P + '__card, .' + P + '__outcome').forEach(function (o) {
          if (o === current || o.offsetParent === null) return;
          var r = R(o);
          if (r.t >= c.b - 2 && r.r > c.l + 2 && r.l < c.r - 2 && r.t < below) below = r.t;
        });
        if (engineBox && engineBox.contains(current)) below = Math.min(below, R(engineBox).b);
        var yc = below === Infinity ? c.b + 0.9 * em : (c.b + below) / 2;
        var sx = current.closest('.' + P + '__context-item--problem') ? c.l + c.w * 0.75 : (c.l + c.r) / 2;
        pts = [[sx, c.b], [sx, yc], [xg, yc], [xg, dy], [dt.l, dy]];
      }
      pts = tidy(pts);
      if (pts.length < 2) return;
      var path = mk('path', 'link-path');
      path.setAttribute('d', roundedD(pts, 0.9 * em));
      var dot = mk('circle', 'link-dot');
      dot.setAttribute('cx', pts[0][0]); dot.setAttribute('cy', pts[0][1]); dot.setAttribute('r', 0.4 * em);
      var e = pts[pts.length - 1], pr = pts[pts.length - 2];
      var ux = Math.sign(e[0] - pr[0]) || dir[0], uy = Math.sign(e[1] - pr[1]) || 0;
      if (uy) ux = 0;
      var L = 0.9375 * em, W = 0.5625 * em;
      var arrow = mk('path', 'link-arrow');
      /* triangle: tip at e, base L behind it, W either side */
      var bx = e[0] - ux * L, by = e[1] - uy * L;
      arrow.setAttribute('d', 'M' + e[0] + ' ' + e[1] + ' L' + (bx + uy * W) + ' ' + (by + ux * W) + ' L' + (bx - uy * W) + ' ' + (by - ux * W) + ' Z');
      linkSvg.appendChild(path); linkSvg.appendChild(dot); linkSvg.appendChild(arrow);
      if (animate && !reduce.matches) {
        var len = path.getTotalLength(), dur = cssMs(root, '--equinet-motion-duration--wipe', 450);
        path.style.strokeDasharray = len; path.style.strokeDashoffset = len;
        dot.style.opacity = 0; arrow.style.opacity = 0;
        void linkSvg.getBoundingClientRect();
        path.style.transition = 'stroke-dashoffset ' + dur + 'ms cubic-bezier(.2,.7,.2,1)';
        dot.style.transition = 'opacity 120ms linear';
        arrow.style.transition = 'opacity 150ms linear ' + Math.round(dur * 0.8) + 'ms';
        path.style.strokeDashoffset = 0; dot.style.opacity = 1; arrow.style.opacity = 1;
        path.addEventListener('transitionend', function () { path.style.strokeDasharray = 'none'; });
      }
    }
    /* draw once the layout has settled, then re-measure quietly (fonts, the panel's entrance, scrollbars) */
    function linkSoon(animate) {
      clearLink();
      if (!flowLineOn || !wide.matches || !current) return;
      requestAnimationFrame(function () {
        drawLink(animate);
        [180, 650].forEach(function (ms) { linkTimers.push(setTimeout(function () { drawLink(false); }, ms)); });
      });
    }
    var linkRaf = 0;
    function relink() { cancelAnimationFrame(linkRaf); linkRaf = requestAnimationFrame(function () { if (!root.classList.contains(P + '--armed')) drawLink(false); }); }
    window.addEventListener('resize', relink);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(relink);
    if (frame && 'ResizeObserver' in window) new ResizeObserver(relink).observe(frame);

    /* ---------------------------------------------------------------- initial state */
    root.setAttribute('data-ebh-view', view);
    applyMode();
    moveIndicator();

    /* ---------------------------------------------------------------- entrance: once, when the hero is in view */
    var seq = entranceSequence();
    var startSelected = phone.matches ? null : defaultBtn;
    /* settle the panels before anything is seen: the default panel shows from the first frame, its path lights later */
    select(startSelected, { quiet: true, noPath: true });
    if (reduce.matches || !('IntersectionObserver' in window) || !seq.length) {
      select(startSelected, { quiet: true });
      return;
    }
    /* arm with transitions off (so nothing animates INTO the hidden state), then play */
    root.classList.add(P + '--arming', P + '--armed');
    var step = seq.length > 1 ? Math.min(stagger, 480 / (seq.length - 1)) : 0;
    seq.forEach(function (s, i) {
      s.el.setAttribute('data-ebh-enter', s.kind);
      s.el.style.setProperty('--' + P + '-enter-d', Math.round(i * step) + 'ms');
    });
    void root.offsetWidth;
    root.classList.remove(P + '--arming');
    var io = new IntersectionObserver(function (entries) {
      if (!entries.some(function (en) { return en.isIntersecting; })) return;
      io.disconnect();
      requestAnimationFrame(function () {
        root.classList.add(P + '--play');
        var total = Math.round((seq.length - 1) * step) + cssMs(root, '--equinet-motion-duration--wipe', 450);
        setTimeout(function () {
          paintPath(current);                        /* the default step's path lights as the blueprint lands */
          linkSoon(true);
          setTimeout(function () {                    /* rest exactly: drop every entrance hook */
            root.classList.remove(P + '--armed', P + '--play');
            seq.forEach(function (s) { s.el.removeAttribute('data-ebh-enter'); s.el.style.removeProperty('--' + P + '-enter-d'); });
          }, 120);
        }, total);
      });
    }, { threshold: 0.15 });
    io.observe(root);

    /* ground → context → flow → engine steps and links → fan → outcomes (the navy accent, last) */
    function entranceSequence() {
      var out = [];
      function add(el, kind) { if (el && el.offsetParent !== null) out.push({ el: el, kind: kind }); }
      add(root.querySelector('.' + P + '__head'), 'rise');
      add(viewBar, 'fade');
      add(root.querySelector('.' + P + '__engine'), 'fade');
      add(root.querySelector('.' + P + '__behind'), 'fade');
      add(root.querySelector('.' + P + '__detail-slot'), 'fade');
      $$(root, '.' + P + '__context-item').forEach(function (li) { add(li, 'rise'); });
      $$(root, '.' + P + '__dotted').forEach(function (d) { add(d, 'draw'); });
      add(flow, 'draw');
      add(root.querySelector('.' + P + '__engine .' + P + '__eyebrow'), 'rise');
      stepLis.forEach(function (li) {
        add(li.querySelector('.' + P + '__card'), 'rise');
        add(li.querySelector('.' + P + '__chain'), 'draw');
      });
      $$(root, '.' + P + '__behind-item').forEach(function (li) { add(li, 'rise'); });
      add(fan, 'draw');
      outcomes.forEach(function (o) { add(o, 'rise'); });
      add(root.querySelector('.' + P + '__source'), 'fade');
      return out;
    }
  }

  function boot() { Array.prototype.forEach.call(document.querySelectorAll(ROOT), init); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
