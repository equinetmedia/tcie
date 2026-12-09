"""Copy for engine_blueprint_hero, compiled from equinetmedia.com and its step pages.
Verified line by line against the live pages on 2026-12-09 (home, the five step pages, the Engine Walkthrough).
Every string here becomes a fields.json default, so the module renders the blueprint on first drop.
Rule: nothing below goes beyond what the site states."""

TITLE = 'How the Commercial Intelligence Engine connects the site'
HINT = 'Select any part of the blueprint to explore it'
ENGINE_LABEL = 'The Commercial Intelligence Engine'
BEHIND_LABEL = 'Behind the Engine'
DETAIL_PROMPT = 'Select any part of the blueprint to see what it does and how it connects to the Engine.'
SOURCE = 'Campaigns end. Systems compound.'
VIEWS = dict(label='Blueprint sections', context='Context', engine='Engine', outcomes='Outcomes', behind='Behind it')

CONTEXT = [
 dict(name='Market demand', desc='All three sectors are forecast to grow', icon='trending-up', problem=False,
      detail='<p>Electronics, life sciences and packaging contract manufacturing are all forecast to grow, with the CAGRs '
             'listed on the Equinet home page running from 5.3% (co-packing) to 8.1% (CMO).</p>'),
 dict(name='One shared problem', desc='Suppliers look alike, so price decides', icon='circle-alert', problem=True,
      detail='<p>Regulators and production environments differ across electronics, life sciences and packaging, but the commercial challenge does not. '
             'Buyers see similar accreditations, tolerances and capability statements, the real differentiators often sit behind '
             'customer NDAs, and price becomes the deciding factor.</p>'),
 dict(name='Commercial friction', desc='A measured plant, a front office run on judgement', icon='factory', problem=False,
      detail='<p>The plant runs on measurement, process control and quality gates. The commercial front office usually runs on '
             'judgement and experience. The report <em>Beyond the Shop Floor</em> covers why buyers cannot tell contract '
             'manufacturers apart and what the front office can learn from production.</p>'),
]

STEPS = [
 dict(name='Commercial Diagnostic', icon='diagnostic', tagline='What limits your growth', chips=['90-minute workshop', 'Written findings'],
      detail='<p>A 90-minute workshop for leadership teams who need a clearer view of what limits growth. A short survey '
             'comes first, and a concise written summary of findings and the most sensible next step follows.</p>',
      link='https://www.equinetmedia.com/commercial-diagnostic', link_text='Explore the Commercial Diagnostic'),
 dict(name='Commercial Positioning', icon='positioning', tagline='The case for choosing you', chips=['Value proposition', 'Proof points'],
      detail='<p>Five or six facilitated sessions document why customers choose you, who you are for, and your technical and '
             'regulatory boundaries. The output is the positioning the Step 3 knowledge base is built from.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Commercial Systems', icon='systems', tagline='True to how you win business', chips=['Knowledge base', 'Content system', 'Orchestration'],
      detail='<p>A governed knowledge base of verified positioning, a content system for each buyer persona and sector, and an '
             'orchestration layer linking them, with every output governed before release.</p>',
      link='https://www.equinetmedia.com/commercial-systems', link_text='Explore Commercial Systems'),
 dict(name='Commercial Data', icon='data', tagline='One source of qualified data', chips=['Market map', 'Buying signals'],
      detail='<p>An audited, standardised CRM; your market mapped into a named list of accounts worth pursuing now, each enriched; and '
             'buying signals tracked, scored and segmented in HubSpot.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
 dict(name='Market Amplification', icon='amplification', tagline='Known before the shortlist', chips=['ABM', 'Advertising', 'AEO'],
      detail='<p>Account-based marketing, advertising and answer engine optimisation keep you known when your market is not buying '
             'and in front of the right accounts when it is.</p>',
      link='https://www.equinetmedia.com/market-amplification', link_text='Explore Market Amplification'),
]

OUTCOMES = [
 dict(name='Compete on more than price', desc='Your case put in front of buyers before they compare', icon='scale'),
 dict(name='Plan against a pipeline the board trusts', desc='One shared source of qualified data', icon='chart-line'),
 dict(name='Keep your expertise when people leave', desc='Held in a governed knowledge base', icon='library-big'),
]

BEHIND = [
 dict(name='Start with the Walkthrough', desc='45 minutes, then a written report', icon='signpost',
      detail='<p>A 45-minute call for the CEO, Commercial Director or Marketing Lead (one person is enough). It covers your '
             'business and all five Engine steps, and nothing is quoted on the call. A written report follows within one '
             'business day, marking each step and its parts as in place, partial or absent.</p>',
      link='https://www.equinetmedia.com/book-an-engine-walkthrough', link_text='Book an Engine Walkthrough'),
 dict(name='The story behind it', desc='HubSpot partner since 2011; 100+ leadership workshops', icon='history',
      detail='<p>Equinet has been a HubSpot Solutions Partner since 2011 and has worked with contract manufacturers since 2013. '
             'The Engine\'s first two steps come from 15 years of positioning work with leadership teams, and Equinet has run '
             '100+ leadership workshops. The Engine launched in October 2026.</p>',
      link='', link_text=''),
 dict(name='The Engine Team', desc='Eight specialists, each mapped to a part of the Engine', icon='users',
      detail='<ul><li>Jeremy Knight, Architect (the Engine)</li><li>Eric Swain, Diagnostic and Positioning</li>'
             '<li>Lucy James, Integrator (orchestration)</li><li>Amandine Delbergue, Calibrator (connected data loop)</li>'
             '<li>Katie Hughes, Custodian (knowledge base)</li><li>Megan Clack, Editor (content system)</li>'
             '<li>Paul vd Merwe, Interpreter (visual language)</li><li>Ben Luckman, Technician (infrastructure)</li></ul>',
      link='', link_text=''),
 dict(name='Proof: JJS Manufacturing', desc='15–25 new business opportunities a month', icon='award',
      detail='<p>In 2013 Equinet built a HubSpot-based system to give JJS Manufacturing a steady flow of qualified enquiries, '
             'cited as 15–25 new business opportunities a month. Turnover doubled over the next eight years, ESCATEC acquired '
             'the business in 2021, and Equinet still works with the team.</p>',
      link='', link_text=''),
]

# icons an editor can choose from (Lucide, vendored in the design-system repo; inlined, never a font or icon field)
ICONS = ['trending-up', 'circle-alert', 'factory', 'signpost', 'history', 'users', 'award', 'scale', 'chart-line',
         'library-big', 'target', 'database', 'megaphone', 'layers', 'cog', 'shield-check', 'lightbulb', 'compass']
UI_ICONS = ['cog', 'layers', 'arrow-right', 'arrow-left']
