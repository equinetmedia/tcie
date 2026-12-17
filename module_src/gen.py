"""Generate engine_blueprint_hero.module/ (module.html, module.css, module.js, fields.json, meta.json).
Colours, radii, shadows and motion come from the Equinet repo's tokens.css: T(name) becomes
var(--equinet-name, <value read from tokens.css>), so a fallback can never drift from its token."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '/home/claude/Equinet-Design-System/skills/equinet-infographic/scripts')
from eqg import LUC

# tokens come from the client's CURRENT tokens.css (the file the portal serves), never from the repo clone
TOK_FILE = os.environ.get('EQUINET_TOKENS', '/home/claude/tokens/equinet-tokens.css')
_defs = dict(re.findall(r'(--equinet-[a-z0-9-]+)\s*:\s*([^;]+);', open(TOK_FILE).read()))
def _res(x, d=0):
    x = re.sub(r'\s*/\*.*', '', x.strip(), flags=re.S).strip()
    m = re.fullmatch(r'var\((--[a-z0-9-]+)(?:\s*,\s*([^)]*))?\)', x)
    if m and d < 10:
        return _res(_defs[m.group(1)], d + 1) if m.group(1) in _defs else (m.group(2) or '')
    return x
TOKENS = {k: _res(v) for k, v in _defs.items()}
import content as C

CORE = 'engine_blueprint_hero'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else f'/home/claude/{CORE}.module'
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- module.css
def tok(m):
    name = m.group(1); key = '--equinet-' + name
    if key not in TOKENS: raise SystemExit(f'{key} is not in tokens.css')
    return f'var({key}, {TOKENS[key]})'
css = open(f'{HERE}/module.css.tmpl').read()
css = re.sub(r'T\(([a-z0-9-]+)\)', tok, css)
css = css.replace('--L-', f'--{CORE}-').replace('EBH', CORE)
open(f'{OUT}/module.css', 'w').write(css)

# ---------------------------------------------------------------- module.html (icons inlined from the repo's Lucide set)
def svg(name):
    s = open(LUC + name + '.svg').read()
    inner = re.sub(r'\s+', ' ', re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)).replace(' />', '/>').strip()
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" focusable="false" role="presentation">{inner}</svg>')
names = list(dict.fromkeys(C.ICONS + C.UI_ICONS))
macro = ''.join(('{% if' if i == 0 else '{% elif') + f" icon_name == '{n}' %}}{{# lucide/{n} #}}{svg(n)}" for i, n in enumerate(names)) + '{% endif %}'
# the five service marks (design system assets/icons/service-marks): tile + white glyph, drawn inline; colours come from CSS tokens
MARKS = '/home/claude/Equinet-Design-System/assets/icons/service-marks/'
def mark(n):
    s = open(f'{MARKS}mark-commercial-{n}.svg' if n != 'amplification' else f'{MARKS}mark-market-amplification.svg').read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    inner = re.sub(r'\s+fill="[^"]*"', '', inner)
    inner = inner.replace('data-role="tile"', 'class="engine_blueprint_hero__mark-tile"').replace('data-role="glyph"', 'class="engine_blueprint_hero__mark-glyph"')
    inner = re.sub(r'\s+', ' ', inner).strip()
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 68.12 68.12" focusable="false" role="presentation">{inner}</svg>'
mmacro = ''.join(('{% if' if i == 0 else '{% elif') + f" mark_name == '{n}' %}}{{# service-mark {n} #}}{mark(n)}" for i, n in enumerate(['diagnostic', 'positioning', 'systems', 'data', 'amplification'])) + '{% endif %}'
html = open(f'{HERE}/module.html.tmpl').read().replace('@@ICON_MACRO@@', macro).replace('@@MARK_MACRO@@', mmacro)
open(f'{OUT}/module.html', 'w').write(html)
open(f'{OUT}/module.js', 'w').write(open(f'{HERE}/module.js').read())

# ---------------------------------------------------------------- fields.json
def link(href): return {"url": {"content_id": None, "type": "EXTERNAL", "href": href}, "open_in_new_tab": False, "no_follow": False}
ICON_CHOICES = [[n, n.replace('-', ' ').capitalize()] for n in C.ICONS]
def text(name, label, default, help_text, **kw): return dict(name=name, label=label, type='text', default=default, help_text=help_text, **kw)
def icon(name, default): return dict(name=name, label='Icon', type='choice', display='select', choices=ICON_CHOICES, default=default,
                                    help_text='Lucide icon from the Equinet design system, drawn inline (not an icon font).')
def rich(name, default, help_text): return dict(name=name, label='Detail panel text', type='richtext', default=default, help_text=help_text)
def occ(mn, mx, d): return {"min": mn, "max": mx, "sorting_label_field": None, "default": d}

fields = [
 text('blueprint_title', 'Blueprint title', C.TITLE, 'Names the blueprint. Shown above it and used as the section’s accessible name.'),
 dict(name='blueprint_title_heading_level', label='Title heading level', type='choice', display='select',
      choices=[[f'h{i}', f'H{i}'] for i in range(1, 7)], default='h2',
      help_text='H2 by default. Choose H1 only if this hero is the page’s main heading and no other H1 is on the page. Panel titles use the next level down.'),
 dict(name='show_blueprint_title', label='Show the title', type='boolean', display='toggle', default=True,
      help_text='When off, the title is still used as the accessible name of the section.'),
 text('blueprint_hint', 'Instruction line', C.HINT, 'Short line telling visitors the blueprint is interactive. Leave empty to hide it.'),

 dict(name='context_items', label='Context row', type='group', occurrence=occ(3, 3, 3),
      help_text='Exactly three cards. Mark one as the problem: it is drawn as the orange focus box, the others link to it, and it flows into the Engine.',
      children=[
        text('context_items_name', 'Name', '', 'Card heading. Keep to one line (about 20 characters) so the three cards share a title line.'),
        text('context_items_description', 'One-line description', '', 'Shown on the card and as the lead line of its detail panel.'),
        icon('context_items_icon', 'trending-up'),
        dict(name='context_items_is_problem', label='This is the problem (focus box)', type='boolean', display='toggle', default=False,
             help_text='Turn on for one card only, normally the middle one.'),
        rich('context_items_detail', '', 'Opens in the detail panel when the card is selected.'),
      ],
      default=[dict(context_items_name=c['name'], context_items_description=c['desc'], context_items_icon=c['icon'],
                    context_items_is_problem=c['problem'], context_items_detail=c['detail']) for c in C.CONTEXT]),

 text('engine_label', 'Engine label', C.ENGINE_LABEL, 'Eyebrow on the dashed Engine container.'),
 dict(name='steps', label='Engine steps', type='group', occurrence=occ(3, 6, 5),
      help_text='Each step builds on the one before it. Three to six steps; five fit the design best.',
      children=[
        text('steps_name', 'Step name', '', 'Two short words fit the card best, e.g. "Commercial Data".'),
        text('steps_tagline', 'Tagline', '', 'One line under the name; also the lead line of the detail panel.'),
        dict(name='steps_icon', label='Service mark', type='choice', display='select', default='diagnostic',
             choices=[['diagnostic', 'Commercial Diagnostic'], ['positioning', 'Commercial Positioning'], ['systems', 'Commercial Systems'],
                      ['data', 'Commercial Data'], ['amplification', 'Market Amplification']],
             help_text='The Equinet service mark for this step (dark tile, white glyph), from the design system. Defaults match the step order.'),
        dict(name='steps_chips', label='What the step involves (chips)', type='group', occurrence=occ(0, 6, 2),
             help_text='Short labels shown as chips in the detail panel.',
             children=[text('steps_chips_label', 'Chip label', '', 'One to three words.')],
             default=[{"steps_chips_label": "Chip"}, {"steps_chips_label": "Chip"}]),
        rich('steps_detail', '', 'What the step is, what it produces and how it feeds the next step.'),
        text('steps_link_text', 'Link text', '', 'Link at the end of the detail panel. Leave empty to hide the link.'),
        dict(name='steps_link', label='Link', type='link', default=link(''), supported_types=['EXTERNAL', 'CONTENT'],
             help_text='Usually the step’s own page.'),
      ],
      default=[dict(steps_name=s['name'], steps_tagline=s['tagline'], steps_icon=s['icon'], steps_chips=[{"steps_chips_label": c} for c in s['chips']],
                    steps_detail=s['detail'], steps_link_text=s['link_text'], steps_link=link(s['link'])) for s in C.STEPS]),
 dict(name='default_open_step', label='Step open on load', type='choice', display='select',
      choices=[['0', 'None (show the instruction)']] + [[str(i), f'Step {i}'] for i in range(1, 7)], default='1',
      help_text='Desktop and tablet open this step’s detail when the page loads. Phones always start closed.'),

 dict(name='outcomes', label='Outcomes', type='group', occurrence=occ(1, 4, 3),
      help_text='The navy outcome boxes the Engine fans out to. Keep them parallel: one kind of outcome.',
      children=[text('outcomes_name', 'Outcome', '', 'Short outcome heading.'),
                text('outcomes_description', 'Description', '', 'One short line.'),
                icon('outcomes_icon', 'scale')],
      default=[dict(outcomes_name=o['name'], outcomes_description=o['desc'], outcomes_icon=o['icon']) for o in C.OUTCOMES]),

 text('platform_label', 'Around the Engine label', C.PLATFORM_LABEL, 'Kicker on the detail panels of the cards under the Engine heading.'),
 dict(name='platform_items', label='Around the Engine cards', type='group', occurrence=occ(0, 3, 2),
      help_text='Compact cards beside the Engine heading: the platform it runs on and work built alongside it. Each opens a detail panel.',
      children=[
        text('platform_items_name', 'Name', '', 'Two or three words.'),
        text('platform_items_description', 'One-line description', '', 'Lead line of the detail panel.'),
        icon('platform_items_icon', 'blocks'),
        rich('platform_items_detail', '', 'Opens in the detail panel when the card is selected.'),
        text('platform_items_link_text', 'Link text', '', 'Leave empty to hide the link.'),
        dict(name='platform_items_link', label='Link', type='link', default=link(''), supported_types=['EXTERNAL', 'CONTENT'], help_text=''),
      ],
      default=[dict(platform_items_name=b['name'], platform_items_description=b['desc'], platform_items_icon=b['icon'],
                    platform_items_detail=b['detail'], platform_items_link_text=b['link_text'], platform_items_link=link(b['link'])) for b in C.PLATFORM]),

 text('history_label', 'History heading', C.HISTORY_LABEL, 'Eyebrow above the timeline under the blueprint.'),
 text('history_proven_label', 'Established group label', C.HISTORY_GROUPS['proven'], 'Key for the milestones that came before the Engine; also the kicker in their detail panels.'),
 text('history_new_label', 'New group label', C.HISTORY_GROUPS['new'], 'Key for the Engine milestones (pale orange cards); also the kicker in their detail panels.'),
 dict(name='history_items', label='History milestones', type='group', occurrence=occ(0, 10, 8),
      help_text='The timeline under the blueprint, oldest first, with the Engine milestones last. Eight fit comfortably in a row on desktop: keep names to two or three words. Each opens its own detail panel; Previous and Next step through them.',
      children=[
        text('history_items_year', 'Year', '', 'Four digits, shown on the card.'),
        text('history_items_name', 'Name', '', 'Short card label, two or three words.'),
        text('history_items_description', 'One-line description', '', 'Shown on phones and tablets, and as the lead line of the detail panel.'),
        dict(name='history_items_group', label='Group', type='choice', display='select', choices=[['proven', 'Established (before the Engine)'], ['new', 'New (the Engine)']],
             default='proven', help_text='New milestones get the pale orange focus-box style. Keep them last.'),
        icon('history_items_icon', 'flag'),
        rich('history_items_detail', '', 'Opens in the detail panel when the card is selected. Optional.'),
        text('history_items_link_text', 'Link text', '', 'Leave empty to hide the link.'),
        dict(name='history_items_link', label='Link', type='link', default=link(''), supported_types=['EXTERNAL', 'CONTENT'], help_text=''),
      ],
      default=[dict(history_items_year=h['year'], history_items_name=h['name'], history_items_description=h['desc'], history_items_group=h['group'],
                    history_items_icon=h['icon'], history_items_detail=h['detail'], history_items_link_text=h['link_text'],
                    history_items_link=link(h['link'])) for h in C.HISTORY]),

 text('involves_label', 'Chips heading', 'What it involves', 'Small heading above the chips in each step’s detail panel.'),
 text('pager_prev_label', 'Previous step label', 'Previous', 'Button in each step’s detail panel; the step name is added after it.'),
 text('pager_next_label', 'Next step label', 'Next', 'Button in each step’s detail panel; the step name is added after it.'),
 text('close_label', 'Close button label (screen readers)', 'Close details', 'Names the popup\'s close button for screen readers.'),
 text('detail_label', 'Detail panel label (screen readers)', 'Blueprint details', 'Not shown; names the popup for screen readers.'),
 text('detail_prompt', 'Detail panel prompt', C.DETAIL_PROMPT, 'Shown in the detail panel while nothing is selected.'),
 dict(name='view_tabs', label='Section tabs (tablet and phone)', type='group',
      help_text='Below 1280px the blueprint becomes an explorer with one tab per section.',
      children=[text('view_tabs_label', 'Tab list label (screen readers)', C.VIEWS['label'], 'Not shown; read out by screen readers.'),
                text('view_tabs_context', 'Context tab', C.VIEWS['context'], ''),
                text('view_tabs_engine', 'Engine tab', C.VIEWS['engine'], ''),
                text('view_tabs_outcomes', 'Outcomes tab', C.VIEWS['outcomes'], ''),
                text('view_tabs_history', 'History tab', C.VIEWS['history'], '')]),
 text('source_note', 'Closing line', C.SOURCE, 'Small line under the outcomes. Leave empty to hide it.'),

 dict(name='styles', label='Styles', type='group', tab='STYLE', children=[
    dict(name='background_color', label='Background', type='color', default={"color": TOKENS['--equinet-color-surface--alt'], "opacity": 100},
         help_text='Defaults to the page surface (--equinet-color-surface--alt). Contrast is checked on surface, surface--alt and charade-50; not for dark backgrounds.'),
    dict(name='fill_viewport', label='Fill the screen height', type='boolean', display='toggle', default=True,
         help_text='The hero is at least as tall as the browser window (minus the header offset below).'),
    dict(name='viewport_offset', label='Fixed site header height', type='number', display='slider', min=0, max=200, step=1, suffix='px', default=0,
         help_text='If the site header is fixed over the page, enter its height so the blueprint fills the space below it.'),
    dict(name='section_padding', label='Section padding', type='spacing', visibility={}, default={"padding": {
         "top": {"value": 0, "units": "px"}, "right": {"value": 0, "units": "px"},
         "bottom": {"value": 0, "units": "px"}, "left": {"value": 0, "units": "px"}}},
         help_text='Extra space outside the blueprint. The blueprint keeps its own scaled margins; phones cap this at 24px top and bottom, 16px sides.'),
 ]),
]
# tidy: drop empty help_text and the placeholder visibility
def clean(f):
    if f.get('help_text') == '': del f['help_text']
    f.pop('visibility', None)
    for c in f.get('children', []): clean(c)
for f in fields: clean(f)
json.dump(fields, open(f'{OUT}/fields.json', 'w'), indent=2, ensure_ascii=False)

json.dump({"label": CORE, "host_template_types": ["PAGE"], "is_available_for_new_content": True,
           "categories": ["DESIGN", "FUNCTIONALITY"]}, open(f'{OUT}/meta.json', 'w'), indent=2)
print('wrote', OUT, sorted(os.listdir(OUT)))
