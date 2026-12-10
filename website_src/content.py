"""Copy for website_blueprint_hero: how the connected website (equinetmedia.com/b2b-website-design) draws on the
Commercial Intelligence Engine.
Source of truth: the Websites page, read in Chrome on 2026-12-10 (exact text). Context from the Engine page and the
four step pages it relates to (Positioning, Systems, Data, Amplification) and the GDD guide.
Every string here becomes a fields.json default, so the module renders the blueprint on first drop.
Rule: nothing below goes beyond what the site states. Relations the Websites page states are drawn as such; where a
relation comes from a step page (e.g. Deployment Governance covering the website) it is quoted from that page."""

TITLE = 'How a connected website draws on the Engine'
HINT = 'Select any part of the blueprint to explore it'
ENGINE_LABEL = 'The Commercial Intelligence Engine'
BEHIND_LABEL = 'How we build it'
DETAIL_PROMPT = 'Select any part of the blueprint to see what it does and how it connects to the Engine.'
SOURCE = 'Built from your data, and positioned at the centre of your commercial front end.'
VIEWS = dict(label='Blueprint sections', context='Context', engine='Engine', outcomes='The website', behind='How we build')

# Context row: the page's framing. The middle card is the focus box that flows into the Engine.
CONTEXT = [
 dict(name='A parallel project', desc='Built alongside the Engine, not after it', icon='git-merge', focus=False,
      detail='<p>Your website is a parallel project, not a sequential one. It is built on the Commercial Intelligence Engine, '
             'the methodology for aligning your positioning, data and campaigns, and the CRM that holds them.</p>',
      link='https://www.equinetmedia.com/the-commercial-intelligence-engine', link_text='See the full methodology'),
 dict(name='One commercial picture', desc='Behind every page, kept connected', icon='network', focus=True,
      detail='<p>Positioning, data and campaigns stay connected, so what the site says, what it knows and what it promotes '
             'update automatically.</p><p>That picture is the Engine below: Commercial Positioning sets what the site says, '
             'Commercial Data what it knows, and Market Amplification what it promotes and shows machines.</p>',
      link='https://www.equinetmedia.com/website-consultation-equinet-media', link_text='Talk to us about your website'),
 dict(name='Always evolving', desc='Growth-Driven Design, not set and forget', icon='refresh-cw', focus=False,
      detail='<p>Great results come from insight. With Growth-Driven Design (GDD) the website is a living asset: tested, '
             'learned from and improved continuously.</p>'
             '<ul><li>Fast time to value</li><li>Investment spread out over time</li><li>Data driven decisions</li>'
             '<li>Month-on-month improvement</li></ul>'
             '<p>Traditional design: large up-front costs, often late and over budget, built on opinions.</p>',
      link='https://www.equinetmedia.com/what-is-growth-driven-design', link_text='Read our Guide to GDD'),
]

# The Engine: taglines match the live navigation. Details say what each step gives the website.
STEPS = [
 dict(name='Commercial Diagnostic', icon='diagnostic', tagline='A shared view of what limits growth', chips=['90-minute workshop', 'Written findings'],
      detail='<p>Where the Engine starts: a 90-minute leadership workshop, with a short survey first and written findings after, '
             'that shows where the commercial system limits growth.</p><p>The website does not wait for it. It is a parallel '
             'project, built alongside the Engine rather than after it.</p>',
      link='https://www.equinetmedia.com/commercial-diagnostic', link_text='Explore the Commercial Diagnostic'),
 dict(name='Commercial Positioning', icon='positioning', tagline='The case for choosing you', chips=['Website strategy', 'Content', 'Wireframing', 'Prototyping'],
      detail='<p>Gives the site <strong>what it says</strong>. If your positioning is already defined, website strategy is '
             'inherited rather than repeated, and content is pulled from it rather than developed fresh, so every page argues '
             'the case Commercial Positioning already makes.</p><p>It also sets the messaging hierarchy before a wireframe is '
             'drawn, and prototypes are checked against it before build.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Commercial Systems', icon='systems', tagline='Everything you say from one source', chips=['Knowledge base', 'Content system', 'Deployment Governance'],
      detail='<p>Holds the verified case in HubSpot: a knowledge base built from Positioning, a content system and an '
             'orchestration layer.</p><p>Deployment Governance covers what goes out across your website, LinkedIn, email and '
             'sales material, so the site says what everything else says.</p>',
      link='https://www.equinetmedia.com/commercial-systems', link_text='Explore Commercial Systems'),
 dict(name='Commercial Data', icon='data', tagline='One commercial record you can trust', chips=['One HubSpot record', 'Smart goals', 'Performance data'],
      detail='<p>Gives the site <strong>what it knows</strong>. It reads from one HubSpot record, so it knows what sales knows, '
             'the moment they know it.</p><p>The loop runs both ways: website goals are measured against pipeline and revenue, '
             'and performance data feeds directly into Commercial Data, so what the site learns is available across the '
             'commercial system.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
 dict(name='Market Amplification', icon='amplification', tagline='Known before the shortlist', chips=['AEO', 'Priority pages', 'Paid reach'],
      detail='<p>Covers <strong>what the site shows machines</strong> and what it promotes. Answer engine optimisation makes your '
             'verified data the version AI engines read, so AI-driven search can find and cite you accurately. Up to three '
             'priority pages are restructured with whoever manages your website.</p><p>Paid reach runs on LinkedIn, search and '
             'trade publications, and every click lands in HubSpot against the account.</p>',
      link='https://www.equinetmedia.com/market-amplification', link_text='Explore Market Amplification'),
]

# Outcomes: the Engine fans out to the connected website's three parts (the page's three pillars, word for word).
OUTCOMES = [
 dict(name='What it says', desc='Grounded in positioning for the markets you serve, shaped by how your buyers actually decide.', icon='message-square-quote'),
 dict(name='What it knows', desc='Reads from one HubSpot record, so it knows what sales knows, the moment they know it.', icon='database'),
 dict(name='What it shows machines', desc='Built so AI-driven search can find and cite it accurately, not just index it the way Google does.', icon='bot'),
]

PLATFORM_LABEL = 'Around the Engine'
PLATFORM = [
 dict(name='Built on HubSpot', desc='Site and CRM read the same record', icon='blocks',
      detail='<p>The website runs on HubSpot CMS, sharing a record with everything else, so pages publish and personalise '
             'without custom development. Pages personalise by industry, stage or account, and every form submission lands '
             'directly where your sales process already expects it.</p>',
      link='https://www.equinetmedia.com/equinet-hubspot-partner', link_text='See how HubSpot runs the Engine'),
 dict(name='Website stories', desc='Results from websites we have built', icon='trophy',
      detail='<ul><li>Escatec: 20x traffic increase, from 1k to 20k a month</li><li>Belden-PPC: 196% increase in website traffic</li>'
             '<li>Cognidox: 400% increase in qualified leads</li></ul>'
             '<p>OAG’s Director of Digital Marketing and Demand Generation on their post-rebrand site: delivered on time and '
             'on budget, with excellent communication.</p>',
      link='https://www.equinetmedia.com/case-studies', link_text='See more of our work'),
]

# Footer navigation: the six build steps, each tied to the part of the Engine the page says it draws on.
BEHIND = [
 dict(name='Journey Mapping', desc='From problem to decision, market by market', icon='route',
      detail='<p>Grounded in how buyers in the markets you serve move from problem to decision, not a generic funnel template.</p>'
             '<p>Draws on <strong>Commercial Positioning</strong>, whose “Who You Are For” work maps customer profiles and buying committees.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Smart Goal Setting', desc='Pipeline and revenue, not traffic alone', icon='goal',
      detail='<p>Measured against the commercial goals that actually move the business, pipeline and revenue, not traffic '
             'treated as success on its own.</p><p>Measured in <strong>Commercial Data</strong>, the one record pipeline lives in.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
 dict(name='Wireframing', desc='Messaging hierarchy decided first', icon='layout-template',
      detail='<p>The messaging hierarchy is decided before a single wireframe is drawn, so the structure reflects what a buyer '
             'needs to know first.</p><p>Draws on <strong>Commercial Positioning</strong>: its messaging and proof points.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Prototyping', desc='Checked against your positioning', icon='panels-top-left',
      detail='<p>Copy and layout are checked against the positioning built for the markets you serve before they move to build.</p>'
             '<p>Checked against <strong>Commercial Positioning</strong>.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Building', desc='HubSpot CMS, one shared record', icon='hammer',
      detail='<p>The website runs on HubSpot CMS, sharing a record with everything else, so pages publish and personalise '
             'without custom development.</p><p>Runs on <strong>HubSpot</strong>, the same platform as the Engine.</p>',
      link='https://www.equinetmedia.com/equinet-hubspot-partner', link_text='See how HubSpot runs the Engine'),
 dict(name='Monitoring & Improving', desc='What the site learns feeds back', icon='gauge',
      detail='<p>Performance data feeds back into the same record that everything else draws on, so what the site learns '
             'doesn’t stay siloed.</p><p>Feeds <strong>Commercial Data</strong>, and drives the Growth-Driven Design cycle.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
]

# icons an editor can choose from (Lucide, vendored in the design-system repo; inlined, never a font or icon field)
ICONS = ['git-merge', 'network', 'refresh-cw', 'message-square-quote', 'database', 'bot', 'blocks', 'trophy',
         'route', 'goal', 'layout-template', 'panels-top-left', 'hammer', 'gauge', 'search', 'sparkles', 'target',
         'megaphone', 'app-window', 'chart-line', 'compass', 'map', 'rocket', 'book-open']
UI_ICONS = ['cog', 'layers', 'arrow-right', 'arrow-left', 'x']
