"""Copy for website_blueprint_hero (parallel tracks): the website build beside the Commercial Intelligence Engine,
joined by one HubSpot record.
Source of truth: equinetmedia.com/b2b-website-design, read in Chrome on 2026-12-10 (exact text). Context from the Engine
page, the Positioning, Systems, Data and Amplification pages, and the GDD guide.
Every string here becomes a fields.json default, so the module renders the blueprint on first drop.
Rule: nothing below goes beyond what the site states. A link between a build step and an Engine step is drawn only where
the Websites page (or the step page) says the build step uses it."""

TITLE = 'A parallel project: your website and the Engine'
HINT = 'Select any part of the blueprint to explore it'
ENGINE_LABEL = 'The Commercial Intelligence Engine'
SITE_LABEL = 'Your website, built in parallel'
LOOP_LABEL = 'Feeds back'
RELATION = dict(draws='Draws on', back='Feeds back into', used='Used on the website')
DETAIL_PROMPT = 'Select any part of the blueprint to see what it does and how it connects.'
SOURCE = 'Your website is a parallel project, not a sequential one.'
VIEWS = dict(label='Blueprint sections', engine='Engine', record='One record', website='Website')

# Track 1: the Engine. Taglines match the live navigation. feeds = a connector into the shared record.
STEPS = [
 dict(name='Commercial Diagnostic', icon='diagnostic', tagline='A shared view of what limits growth', feeds=False,
      chips=['90-minute workshop', 'Written findings'],
      detail='<p>Where the Engine starts: a 90-minute leadership workshop, with a short survey first and written findings '
             'after, that shows where the commercial system limits growth.</p><p>The website does not wait for it. It runs as '
             'a parallel project beside the Engine, not after it.</p>',
      link='https://www.equinetmedia.com/commercial-diagnostic', link_text='Explore the Commercial Diagnostic'),
 dict(name='Commercial Positioning', icon='positioning', tagline='The case for choosing you', feeds=True,
      chips=['Website strategy', 'Content'],
      detail='<p>Gives the site <strong>what it says</strong>. If your positioning is already defined, website strategy is '
             'inherited rather than repeated, and content is pulled from it rather than developed fresh, so every page argues '
             'the case Commercial Positioning already makes.</p>',
      link='https://www.equinetmedia.com/commercial-positioning', link_text='Explore Commercial Positioning'),
 dict(name='Commercial Systems', icon='systems', tagline='Everything you say from one source', feeds=True,
      chips=['Knowledge base', 'Content system', 'Deployment Governance'],
      detail='<p>Holds the verified case in HubSpot: a knowledge base built from Positioning, a content system and an '
             'orchestration layer. Deployment Governance covers what goes out across your website, LinkedIn, email and sales '
             'material, so the site says what everything else says.</p>',
      link='https://www.equinetmedia.com/commercial-systems', link_text='Explore Commercial Systems'),
 dict(name='Commercial Data', icon='data', tagline='One commercial record you can trust', feeds=True,
      chips=['Clean CRM', 'Buying signals'],
      detail='<p>Gives the site <strong>what it knows</strong>: it reads from one HubSpot record, so it knows what sales knows, '
             'the moment they know it.</p><p>The loop closes here. Website performance data feeds directly into Commercial '
             'Data, the same loop the rest of the Engine runs on, so what the site learns about visitors and campaigns is '
             'available everywhere else.</p>',
      link='https://www.equinetmedia.com/commercial-data', link_text='Explore Commercial Data'),
 dict(name='Market Amplification', icon='amplification', tagline='Known before the shortlist', feeds=True,
      chips=['AEO', 'Priority pages', 'Paid reach'],
      detail='<p>Covers <strong>what the site shows machines</strong> and what it promotes. Answer engine optimisation makes '
             'your verified data the version AI engines read, so AI-driven search can find and cite you accurately. Up to '
             'three priority pages are restructured with whoever manages your website.</p>',
      link='https://www.equinetmedia.com/market-amplification', link_text='Explore Market Amplification'),
]

# The hub: the record both tracks share, with the page's three pillars (word for word).
HUB = dict(name='One HubSpot record', desc='Your site and your CRM read the same record', icon='database',
  pillars=[
    dict(name='What it says', icon='message-square-quote'),
    dict(name='What it knows', icon='database'),
    dict(name='What it shows machines', icon='bot'),
  ],
  detail='<p>Positioning, data and campaigns stay connected, so what the site says, what it knows and what it promotes update '
         'automatically.</p><ul><li><strong>What it says:</strong> grounded in positioning for the markets you serve, shaped by '
         'how your buyers actually decide.</li><li><strong>What it knows:</strong> reads from one HubSpot record, so it knows '
         'what sales knows, the moment they know it.</li><li><strong>What it shows machines:</strong> built so AI-driven search '
         'can find and cite it accurately, not just index it the way Google does.</li></ul><p>Pages personalise by industry, '
         'stage or account without custom development, and every form submission lands where your sales process already '
         'expects it.</p>',
  link='https://www.equinetmedia.com/equinet-hubspot-partner', link_text='See how HubSpot runs the Engine')

# Track 2: the six build steps. draws = the Engine step it uses (0 = the record itself); back = it feeds the record (the loop).
SITE = [
 dict(name='Journey Mapping', desc='Problem to decision, by market', draws=2, back=False,
      detail='<p>Grounded in how buyers in the markets you serve move from problem to decision, not a generic funnel template.</p>'),
 dict(name='Smart Goal Setting', desc='Pipeline and revenue, not traffic', draws=4, back=False,
      detail='<p>Measured against the commercial goals that actually move the business, pipeline and revenue, not traffic '
             'treated as success on its own.</p>'),
 dict(name='Wireframing', desc='Messaging hierarchy first', draws=2, back=False,
      detail='<p>The messaging hierarchy is decided before a single wireframe is drawn, so the structure reflects what a buyer '
             'needs to know first.</p>'),
 dict(name='Prototyping', desc='Checked against positioning', draws=2, back=False,
      detail='<p>Copy and layout are checked against the positioning built for the markets you serve before they move to build.</p>'),
 dict(name='Building', desc='HubSpot CMS, one shared record', draws=0, back=False,
      detail='<p>The website runs on HubSpot CMS, sharing a record with everything else, so pages publish and personalise '
             'without custom development.</p>'),
 dict(name='Monitoring & Improving', desc='What the site learns feeds back', draws=4, back=True,
      detail='<p>Performance data feeds back into the same record that everything else draws on, so what the site learns '
             'doesn’t stay siloed.</p>'),
]

# Pills in the website track's label row
MORE = [
 dict(name='Growth-Driven Design', desc='A website that is always evolving', icon='refresh-cw',
      detail='<p>Great results come from insight. With Growth-Driven Design the website is a living asset: tested, learned from '
             'and improved continuously.</p><ul><li>Fast time to value</li><li>Investment spread out over time</li>'
             '<li>Data driven decisions</li><li>Month-on-month improvement</li></ul>'
             '<p>Traditional design: large up-front costs, often late and over budget, built on opinions.</p>',
      link='https://www.equinetmedia.com/what-is-growth-driven-design', link_text='Read our Guide to GDD'),
 dict(name='Website stories', desc='Results from websites we have built', icon='trophy',
      detail='<ul><li>Escatec: 20x traffic increase, from 1k to 20k a month</li><li>Belden-PPC: 196% increase in website traffic</li>'
             '<li>Cognidox: 400% increase in qualified leads</li></ul>'
             '<p>OAG’s Director of Digital Marketing and Demand Generation on their post-rebrand site: delivered on time and '
             'on budget, with excellent communication.</p>',
      link='https://www.equinetmedia.com/case-studies', link_text='See more of our work'),
 dict(name='Where to start', desc='Talk to us, or book a Walkthrough', icon='signpost',
      detail='<p>Send a message and the team replies within one business day. Or book the Walkthrough: a 45-minute session '
             'through the Commercial Engine, one step at a time.</p>',
      link='https://www.equinetmedia.com/website-consultation-equinet-media', link_text='Talk to us about your website'),
]

# icons an editor can choose from (Lucide, vendored in the design-system repo; inlined, never a font or icon field)
ICONS = ['database', 'message-square-quote', 'bot', 'refresh-cw', 'trophy', 'signpost', 'blocks', 'network', 'git-merge',
         'route', 'goal', 'layout-template', 'panels-top-left', 'hammer', 'gauge', 'search', 'sparkles', 'target',
         'megaphone', 'app-window', 'chart-line', 'compass', 'book-open']
UI_ICONS = ['cog', 'layers', 'arrow-right', 'arrow-left', 'x', 'refresh-cw']
