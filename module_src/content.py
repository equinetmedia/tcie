"""Copy for engine_blueprint_hero, compiled from equinetmedia.com and its step pages.
Re-swept 2026-12-09 late: home, the Engine page, the five step pages, Walkthrough, Websites, Built on HubSpot, Pricing, Resources.
Every string here becomes a fields.json default, so the module renders the blueprint on first drop.
Rule: nothing below goes beyond what the site states."""

TITLE = 'How the Commercial Intelligence Engine connects the site'
HINT = 'Select any part of the blueprint to explore it'
ENGINE_LABEL = 'The Commercial Intelligence Engine'
HISTORY_LABEL = 'Where the Engine comes from'
HISTORY_GROUPS = dict(proven='What is proven', new='What is new')
DETAIL_PROMPT = 'Select any part of the blueprint to see what it does and how it connects to the Engine.'
SOURCE = 'Campaigns end. Systems compound.'
VIEWS = dict(label='Blueprint sections', context='Context', engine='Engine', outcomes='Outcomes', history='History')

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
      detail='<p>A 90-minute workshop that gives leadership one shared view of where the commercial system limits growth. '
             'A short survey comes first and a written summary of findings follows. £3,500 + VAT, credited if you build the Engine.</p>',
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

# Milestones: the About page's timeline (equinetmedia.com/about-us, "What is new and what is proven"). `desc` is the page's
# own line, word for word; `name` is a short card label made from it. Detail copy only restates what the site says.
HISTORY = [
 dict(year='2009', name='Equinet founded', desc='Founded by Jeremy Knight after 20 years in B2B publishing', icon='flag', group='proven',
      detail='', link='', link_text=''),
 dict(year='2011', name='HubSpot partner', desc='HubSpot solutions partner, now Platinum', icon='handshake', group='proven',
      detail='<p>A HubSpot partner since 2011, now Platinum. Recent advances in HubSpot made it possible to connect that work '
             'into one governed system.</p>', link='', link_text=''),
 dict(year='2012', name='Eric Swain joins', desc='Eric Swain joins as a director', icon='user-plus', group='proven',
      detail='<p>Eric Swain is now Ops Director and Principal Strategist, and leads the Diagnostic and Positioning steps of the '
             'Engine.</p>', link='', link_text=''),
 dict(year='2013', name='Manufacturing client', desc='First contract manufacturing client, still a client', icon='factory', group='proven',
      detail='<p>In 2013 Equinet built a HubSpot-based system to give JJS Manufacturing a steady flow of qualified enquiries, '
             'cited as 15–25 new business opportunities a month. Turnover doubled over the next eight years, ESCATEC acquired '
             'the business in 2021, and Equinet still works with the team.</p>',
      link='https://www.equinetmedia.com/jjs-manufacturing', link_text='Read the case study'),
 dict(year='2018', name='Adopts EOS', desc='Adopts the Entrepreneurial Operating System (EOS)', icon='workflow', group='proven',
      detail='', link='', link_text=''),
 dict(year='2022', name='Manufacturing focus', desc='Focus on contract manufacturing', icon='target', group='proven',
      detail='<p>Strategy workshops for more than 15 years, a HubSpot partnership since 2011, and contract manufacturing '
             'clients since 2013: the proven work the Engine is built on.</p>', link='', link_text=''),
 dict(year='2023', name='Engine build begins', desc='Engine development begins', icon='hammer', group='new',
      detail='<p>Three years of development followed. 100+ leadership workshops shaped Steps 1 and 2, and every step was run on '
             'Equinet’s own business first.</p>', link='', link_text=''),
 dict(year='2026', name='The Engine goes live', desc='The Engine goes live on 1 October', icon='rocket', group='new',
      detail='<p>The Commercial Intelligence Engine launched on 1 October 2026. There are no client stories on the Engine yet, and '
             'they will be published as they come.</p>',
      link='https://www.equinetmedia.com/book-an-engine-walkthrough', link_text='Book an Engine Walkthrough'),
]

# icons an editor can choose from (Lucide, vendored in the design-system repo; inlined, never a font or icon field)
ICONS = ['trending-up', 'circle-alert', 'factory', 'signpost', 'history', 'users', 'award', 'scale', 'chart-line',
         'library-big', 'target', 'database', 'megaphone', 'layers', 'cog', 'shield-check', 'lightbulb', 'compass',
         'blocks', 'app-window', 'receipt-pound-sterling', 'book-open', 'flag', 'handshake', 'user-plus',
         'workflow', 'hammer', 'rocket']
UI_ICONS = ['cog', 'layers', 'arrow-right', 'arrow-left', 'x']
