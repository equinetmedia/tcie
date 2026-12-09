"""Copy for engine_blueprint_hero, compiled from equinetmedia.com and its step pages.
Re-swept 2026-12-09 late: home, the Engine page, the five step pages, Walkthrough, Websites, Built on HubSpot, Pricing, Resources.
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
 dict(name='Commercial Diagnostic', icon='diagnostic', tagline='A shared view of what limits growth', chips=['90-minute workshop', 'Written findings'],
      detail='<p>A 90-minute workshop that gives leadership one shared view of where the commercial system limits growth. A short '
             'survey comes first; a written summary of findings and the most sensible next step follows. £3,500 + VAT, credited '
             'if you go on to build the Engine.</p>',
      link='https://www.equinetmedia.com/commercial-diagnostic', link_text='Explore the Commercial Diagnostic'),
 dict(name='Commercial Positioning', icon='positioning', tagline='The case for choosing you', chips=['Value case', 'Proof points'],
      detail='<p>Facilitated sessions in four parts (where you stand, who you are for, why you are chosen, how it gets used) turn '
             'your expertise into a documented value case, narrative and proof points. Step 3 is built on them.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Commercial Systems', icon='systems', tagline='Everything you say from one source', chips=['Knowledge base', 'Content system', 'Orchestration'],
      detail='<p>A governed knowledge base in HubSpot’s context layer, a content system for every buyer persona and sector, and an '
             'orchestration layer linking them. Every output passes three layers of governance before release.</p>',
      link='https://www.equinetmedia.com/commercial-systems', link_text='Explore Commercial Systems'),
 dict(name='Commercial Data', icon='data', tagline='One commercial record you can trust', chips=['Market map', 'Buying signals'],
      detail='<p>One audited view of market, accounts and pipeline in HubSpot: a clean CRM under Data Governance, your market mapped '
             'to a named account list, and sector buying signals scored. A one-way ERP feed is scoped separately.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
 dict(name='Market Amplification', icon='amplification', tagline='Known before the shortlist', chips=['ABM', 'Advertising', 'AEO'],
      detail='<p>Account-based marketing works the Step 4 named accounts, paid reach carries Step 3 content to Step 4 audiences, and '
             'answer engine optimisation has AI tools describe you from verified facts. All three report to one HubSpot record.</p>',
      link='https://www.equinetmedia.com/market-amplification', link_text='Explore Market Amplification'),
]

OUTCOMES = [
 dict(name='Compete on more than price', desc='Your case put in front of buyers before they compare', icon='scale'),
 dict(name='Plan against a pipeline the board trusts', desc='One shared source of qualified data', icon='chart-line'),
 dict(name='Keep your expertise when people leave', desc='Held in a governed knowledge base', icon='library-big'),
]

# Around the Engine: the platform it runs on and the website built alongside it (nav: Built on HubSpot, Websites)
PLATFORM_LABEL = 'Around the Engine'
PLATFORM = [
 dict(name='Built on HubSpot', desc='The operational core the Engine runs on', icon='blocks',
      detail='<p>HubSpot holds the Engine as one record shared by marketing, sales and account management. Positioning feeds Context '
             'Home, Data Hub carries Commercial Data and Marketing Hub carries Market Amplification. Every agent sits under knowledge, '
             'data or deployment governance. Licences are paid to HubSpot; Equinet’s fees cover set-up and running.</p>',
      link='https://www.equinetmedia.com/equinet-hubspot-partner', link_text='See how HubSpot runs the Engine'),
 dict(name='Websites', desc='A connected HubSpot CMS site, built in parallel', icon='app-window',
      detail='<p>A HubSpot CMS website that reads from the same record as the Engine. It inherits your Step 2 positioning, sends form '
             'submissions straight into the sales process and feeds performance back into Commercial Data. It runs in parallel '
             'with the Engine, as a separate project.</p>',
      link='https://www.equinetmedia.com/b2b-website-design', link_text='Explore website design'),
]

BEHIND = [
 dict(name='Walkthrough', desc='Free, 45 minutes, then a written report', icon='signpost',
      detail='<p>A free 45-minute call with Jeremy Knight for a CEO, Commercial Director or Marketing Lead (one person is enough). It '
             'covers your business and all five steps, and nothing is quoted. A written report follows within one business day, '
             'marking each step as in place, partial or absent.</p>',
      link='https://www.equinetmedia.com/book-an-engine-walkthrough', link_text='Book an Engine Walkthrough'),
 dict(name='Pricing', desc='Published prices, excluding VAT', icon='receipt-pound-sterling',
      detail='<ul><li>Commercial Diagnostic: £3,500</li><li>The full Engine, first sector (Steps 2 to 5): £75,000</li>'
             '<li>Each additional sector: £10,000</li><li>Running: £5,000 a month managed, or £2,500 supported</li></ul>'
             '<p>HubSpot licences, media spend, third-party data and ERP integration are paid separately.</p>',
      link='https://www.equinetmedia.com/pricing', link_text='See pricing'),
 dict(name='Our story', desc='HubSpot partner since 2011; 100+ leadership workshops', icon='history',
      detail='<p>A HubSpot partner since 2011, now Platinum, and working with contract manufacturers since 2013. 100+ leadership '
             'workshops shaped Steps 1 and 2. Work on the Engine began in 2023, and it launched in October 2026.</p>',
      link='https://www.equinetmedia.com/about-us', link_text='About Equinet'),
 dict(name='The team', desc='Eight specialists, each mapped to a part of the Engine', icon='users',
      detail='<ul><li>Jeremy Knight, Architect (the Engine)</li><li>Eric Swain, Diagnostic and Positioning</li>'
             '<li>Lucy James, Integrator (orchestration)</li><li>Amandine Delbergue, Calibrator (connected data loop)</li>'
             '<li>Katie Hughes, Custodian (knowledge base)</li><li>Megan Clack, Editor (content system)</li>'
             '<li>Paul vd Merwe, Interpreter (visual language)</li><li>Ben Luckman, Technician (infrastructure)</li></ul>',
      link='', link_text=''),
 dict(name='JJS case study', desc='15–25 new business opportunities a month', icon='award',
      detail='<p>In 2013 Equinet built a HubSpot-based system to give JJS Manufacturing a steady flow of qualified enquiries, '
             'cited as 15–25 new business opportunities a month. Turnover doubled over the next eight years, ESCATEC acquired '
             'the business in 2021, and Equinet still works with the team.</p>',
      link='https://www.equinetmedia.com/jjs-manufacturing', link_text='Read the case study'),
 dict(name='Resources', desc='Papers, guides and case studies', icon='book-open',
      detail='<p>Papers, guides and case studies behind the Engine. Start with <em>Beyond the Shop Floor</em>, on why buyers cannot '
             'tell contract manufacturers apart, then <em>Mind the Trap</em> on commoditisation and <em>Hidden Expertise</em> on '
             'disconnected commercial data.</p>',
      link='https://www.equinetmedia.com/resources', link_text='Browse resources'),
]

# icons an editor can choose from (Lucide, vendored in the design-system repo; inlined, never a font or icon field)
ICONS = ['trending-up', 'circle-alert', 'factory', 'signpost', 'history', 'users', 'award', 'scale', 'chart-line',
         'library-big', 'target', 'database', 'megaphone', 'layers', 'cog', 'shield-check', 'lightbulb', 'compass',
         'blocks', 'app-window', 'receipt-pound-sterling', 'book-open']
UI_ICONS = ['cog', 'layers', 'arrow-right', 'arrow-left']
