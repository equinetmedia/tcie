"""Render module.html with Jinja2 standing in for HubL, inside a deliberately hostile 'theme', for local testing."""
import json, re, sys, base64
sys.path.insert(0, '/home/claude/Equinet-Design-System/skills/equinet-infographic/scripts')
from eqg import FONT_DIR
import jinja2
M = sys.argv[1]; OUT = sys.argv[2]
fields = json.load(open(f'{M}/fields.json'))
def dv(f):
    if f['type'] == 'group':
        if 'occurrence' in f: return [ {c['name']: (it.get(c['name']) if c['name'] in it else dv(c)) for c in f['children']} for it in f['default'] ]
        return {c['name']: dv(c) for c in f['children']}
    return f.get('default')
module = {f['name']: dv(f) for f in fields}
# nested repeater defaults inside repeaters are already lists in the defaults
env = jinja2.Environment(autoescape=False, extensions=['jinja2.ext.do'])
env.filters['convert_rgb'] = lambda h: ', '.join(str(int(h.lstrip('#')[i:i+2], 16)) for i in (0, 2, 4))
tpl = env.from_string(open(f'{M}/module.html').read())
html = tpl.render(module=module, name='module_17', require_css=lambda u: '', get_asset_url=lambda u: u)
tokens = re.sub(r"@import url\([^)]*\);", '', open('/home/claude/tokens/equinet-tokens.css').read())
face = ''.join("@font-face{font-family:'%s';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}" % (fam, w, base64.b64encode(open(f'{FONT_DIR}/SourceSansPro-{w}.woff2','rb').read()).decode()) for w in (400, 600, 700) for fam in ('Source Sans Pro', 'Source Sans 3'))
hostile = """/* a hostile portal theme: the module must not be repainted by any of this */
body{margin:0;font-family:Georgia,serif;color:#333} a{color:#00f} a:visited{color:#800080} a:hover{color:#f00;text-decoration:underline}
button{background:#e00;color:#fff;text-transform:uppercase;padding:20px 40px;border-radius:30px;font-size:22px}
h2,h3{font-size:60px;font-family:Impact,serif;margin:40px 0} p{margin:0 0 30px;font-size:18px;line-height:1.8} ul{margin:20px;padding-left:40px} li{margin-bottom:12px}
ul,ol,li{font-size:16px;line-height:1.75;letter-spacing:.02em} /* lists at body size: shifts the em inside lists (caught 2026-12-10) */"""
nojs = '--nojs' in sys.argv
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>website_blueprint_hero preview</title><style>{face}</style><style>{tokens}</style>{"<style>html,body{margin:0}</style>" if "--clean" in sys.argv else "<style>" + hostile + "</style>"}
<style>{open(f'{M}/module.css').read()}</style></head><body>{html}
{"" if "--clean" in sys.argv else "<div style=\"padding:40px;font-family:sans-serif\">Next section of the page</div>"}
{'' if nojs else '<script>' + open(f'{M}/module.js').read() + '</script>'}</body></html>"""
open(OUT, 'w').write(page); print('wrote', OUT, len(page))
