"""Generate website_blueprint_hero.module/ (module.html, module.css, module.js, fields.json, meta.json).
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

CORE = 'website_blueprint_hero'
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
    inner = inner.replace('data-role="tile"', 'class="website_blueprint_hero__mark-tile"').replace('data-role="glyph"', 'class="website_blueprint_hero__mark-glyph"')
    inner = re.sub(r'\s+', ' ', inner).strip()
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 68.12 68.12" focusable="false" role="presentation">{inner}</svg>'
mmacro = ''.join(('{% if' if i == 0 else '{% elif') + f" mark_name == '{n}' %}}{{# service-mark {n} #}}{mark(n)}" for i, n in enumerate(['diagnostic', 'positioning', 'systems', 'data', 'amplification'])) + '{% endif %}'
html = open(f'{HERE}/module.html.tmpl').read().replace('@@ICON_MACRO@@', macro).replace('@@MARK_MACRO@@', mmacro).replace('WBH', CORE)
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

 # ---- track one: the Engine
 text('engine_label', 'Engine track label', C.ENGINE_LABEL, 'Eyebrow on the dashed Engine container (the top track).'),
 dict(name='steps', label='Engine steps (top track)', type='group', occurrence=occ(3, 6, 5),
      help_text='Each step builds on the one before it. Three to six steps; five fit the design best.',
      children=[
        text('steps_name', 'Step name', '', 'Two short words fit the card best, e.g. "Commercial Data".'),
        text('steps_tagline', 'Tagline', '', 'One line under the name; match the site navigation.'),
        dict(name='steps_icon', label='Service mark', type='choice', display='select', default='diagnostic',
             choices=[['diagnostic', 'Commercial Diagnostic'], ['positioning', 'Commercial Positioning'], ['systems', 'Commercial Systems'],
                      ['data', 'Commercial Data'], ['amplification', 'Market Amplification']],
             help_text='The Equinet service mark for this step (dark tile, white glyph), from the design system.'),
        dict(name='steps_feeds_record', label='Connects to the shared record', type='boolean', display='toggle', default=True,
             help_text='Draws a connector from this step down into the record (the navy hub). Turn off for a step the website does not use directly.'),
        dict(name='steps_chips', label='What the step involves (chips)', type='group', occurrence=occ(0, 6, 2),
             help_text='Short labels shown as chips in the detail panel.',
             children=[text('steps_chips_label', 'Chip label', '', 'One to three words.')],
             default=[{"steps_chips_label": "Chip"}, {"steps_chips_label": "Chip"}]),
        rich('steps_detail', '', 'What the step gives the website. Website steps that draw on it are listed under this automatically.'),
        text('steps_link_text', 'Link text', '', 'Link at the end of the detail panel. Leave empty to hide the link.'),
        dict(name='steps_link', label='Link', type='link', default=link(''), supported_types=['EXTERNAL', 'CONTENT'],
             help_text='Usually the step’s own page.'),
      ],
      default=[dict(steps_name=s['name'], steps_tagline=s['tagline'], steps_icon=s['icon'], steps_feeds_record=s['feeds'],
                    steps_chips=[{"steps_chips_label": c} for c in s['chips']],
                    steps_detail=s['detail'], steps_link_text=s['link_text'], steps_link=link(s['link'])) for s in C.STEPS]),
 dict(name='default_open_step', label='Step open on load (tablet)', type='choice', display='select',
      choices=[['0', 'None (show the instruction)']] + [[str(i), f'Step {i}'] for i in range(1, 7)], default='1',
      help_text='Tablet opens this Engine step’s detail on load. Desktop starts with nothing selected (the popup opens on selection); phones start closed.'),

 # ---- the hub
 dict(name='hub', label='Shared record (the hub)', type='group',
      help_text='The navy bar between the two tracks: the one HubSpot record both draw on, and what the site does with it.',
      children=[
        text('hub_name', 'Name', C.HUB['name'], 'Short heading on the navy bar.'),
        text('hub_description', 'One-line description', C.HUB['desc'], 'Shown on the bar and as the lead line of its detail panel.'),
        icon('hub_icon', C.HUB['icon']),
        dict(name='hub_pillars', label='Pillars on the bar', type='group', occurrence=occ(0, 4, 3),
             help_text='Short labels shown along the right of the bar (desktop) or under it. Two to four words each.',
             children=[text('hub_pillars_name', 'Pillar', '', 'Two to four words.'), icon('hub_pillars_icon', 'database')],
             default=[dict(hub_pillars_name=p['name'], hub_pillars_icon=p['icon']) for p in C.HUB['pillars']]),
        rich('hub_detail', C.HUB['detail'], 'Opens in the detail panel when the bar is selected.'),
        text('hub_link_text', 'Link text', C.HUB['link_text'], 'Leave empty to hide the link.'),
        dict(name='hub_link', label='Link', type='link', default=link(C.HUB['link']), supported_types=['EXTERNAL', 'CONTENT']),
      ]),

 # ---- track two: the website build
 text('site_label', 'Website track label', C.SITE_LABEL, 'Eyebrow on the website container (the bottom track).'),
 dict(name='site_steps', label='Website build steps (bottom track)', type='group', occurrence=occ(3, 8, 6),
      help_text='The build steps in order. Each one is linked to the Engine step it draws on; that step lights up when the card is selected.',
      children=[
        text('site_steps_name', 'Step name', '', 'Two or three words.'),
        text('site_steps_description', 'One-line description', '', 'Shown on the card and as the lead line of its detail panel. Keep it short: six cards share the row.'),
        dict(name='site_steps_draws_on', label='Draws on Engine step', type='choice', display='select', default='0',
             choices=[['0', 'The shared record only']] + [[str(i), f'Engine step {i}'] for i in range(1, 7)],
             help_text='The Engine step this build step uses, by position in the top track. Shown in the panel and lit on the blueprint.'),
        dict(name='site_steps_feeds_back', label='Feeds back into the record (the loop)', type='boolean', display='toggle', default=False,
             help_text='Reverses this step’s connector so it points up into the record, labelled with the loop label. Normally the last step only.'),
        rich('site_steps_detail', '', 'What happens in this step. The linked Engine step and its link are added under it automatically.'),
      ],
      default=[dict(site_steps_name=s['name'], site_steps_description=s['desc'], site_steps_draws_on=str(s['draws']),
                    site_steps_feeds_back=s['back'], site_steps_detail=s['detail']) for s in C.SITE]),
 text('loop_label', 'Loop label', C.LOOP_LABEL, 'Small label on the connector of a step that feeds back into the record.'),

 text('more_label', 'Extras label (screen readers and panel kicker)', 'More on the website', 'Names the small buttons in the website track’s label row.'),
 dict(name='more_items', label='Extras (buttons in the website label row)', type='group', occurrence=occ(0, 3, 3),
      help_text='Compact buttons beside the website track label. Each opens a detail panel. Keep names to two or three words.',
      children=[
        text('more_items_name', 'Name', '', 'Two or three words.'),
        text('more_items_description', 'One-line description', '', 'Lead line of the detail panel.'),
        icon('more_items_icon', 'signpost'),
        rich('more_items_detail', '', 'Opens in the detail panel when the button is selected.'),
        text('more_items_link_text', 'Link text', '', 'Leave empty to hide the link.'),
        dict(name='more_items_link', label='Link', type='link', default=link(''), supported_types=['EXTERNAL', 'CONTENT']),
      ],
      default=[dict(more_items_name=b['name'], more_items_description=b['desc'], more_items_icon=b['icon'],
                    more_items_detail=b['detail'], more_items_link_text=b['link_text'], more_items_link=link(b['link'])) for b in C.MORE]),

 dict(name='relation_labels', label='Link labels in panels', type='group',
      help_text='Words used where a panel names the step on the other track.',
      children=[text('relation_draws', 'Draws on', C.RELATION['draws'], 'Before the Engine step a website step uses.'),
                text('relation_back', 'Feeds back into', C.RELATION['back'], 'For a step that feeds back into the record.'),
                text('relation_used', 'Used on the website', C.RELATION['used'], 'Heading over the website steps listed in an Engine step panel.')]),
 text('involves_label', 'Chips heading', 'What it involves', 'Small heading above the chips in each Engine step panel.'),
 text('pager_prev_label', 'Previous step label', 'Previous', 'Button in each step panel; the step is named after it.'),
 text('pager_next_label', 'Next step label', 'Next', 'Button in each step panel; the step is named after it.'),
 text('close_label', 'Close button label (screen readers)', 'Close details', 'Names the popup’s close button for screen readers.'),
 text('detail_label', 'Detail panel label (screen readers)', 'Blueprint details', 'Not shown; names the popup for screen readers.'),
 text('detail_prompt', 'Detail panel prompt', C.DETAIL_PROMPT, 'Shown in the detail panel while nothing is selected.'),
 dict(name='view_tabs', label='Section tabs (tablet and phone)', type='group',
      help_text='Below 1280px the blueprint becomes an explorer with one tab per section.',
      children=[text('view_tabs_label', 'Tab list label (screen readers)', C.VIEWS['label'], 'Not shown; read out by screen readers.'),
                text('view_tabs_engine', 'Engine tab', C.VIEWS['engine'], ''),
                text('view_tabs_record', 'Record tab', C.VIEWS['record'], ''),
                text('view_tabs_website', 'Website tab', C.VIEWS['website'], '')]),
 text('source_note', 'Closing line', C.SOURCE, 'Small line under the blueprint. Leave empty to hide it.'),

 dict(name='styles', label='Styles', type='group', tab='STYLE', children=[
    dict(name='background_color', label='Background', type='color', default={"color": TOKENS['--equinet-color-surface'], "opacity": 0},
         help_text='Transparent by default (opacity 0), so the page or section background shows through. Raise the opacity to paint a colour. Contrast is checked on surface, surface--alt and charade-50; not for dark backgrounds.'),
    dict(name='fill_viewport', label='Fill the screen height', type='boolean', display='toggle', default=True,
         help_text='The hero is at least as tall as the browser window (minus the header offset below).'),
    dict(name='viewport_offset', label='Fixed site header height', type='number', display='slider', min=0, max=200, step=1, suffix='px', default=0,
         help_text='If the site header is fixed over the page, enter its height so the blueprint fills the space below it.'),
    dict(name='section_padding', label='Section padding', type='spacing', default={"padding": {
         "top": {"value": 0, "units": "px"}, "right": {"value": 0, "units": "px"},
         "bottom": {"value": 0, "units": "px"}, "left": {"value": 0, "units": "px"}}},
         help_text='Extra space outside the blueprint. The blueprint keeps its own scaled margins; phones cap this at 24px top and bottom, 16px sides.'),
 ]),
]
def clean(f):
    if f.get('help_text') == '': del f['help_text']
    for c in f.get('children', []): clean(c)
for f in fields: clean(f)
json.dump(fields, open(f'{OUT}/fields.json', 'w'), indent=2, ensure_ascii=False)

json.dump({"label": CORE, "host_template_types": ["PAGE"], "is_available_for_new_content": True,
           "categories": ["DESIGN", "FUNCTIONALITY"]}, open(f'{OUT}/meta.json', 'w'), indent=2)
print('wrote', OUT, sorted(os.listdir(OUT)))
