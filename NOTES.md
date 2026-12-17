# Checkpoint: engine_blueprint_hero, service-mark step icons (2026-12-09)
- Step cards use the five design-system service marks (diagnostic, positioning, systems, data, amplification), 40px tile, orange when on the signal path.
- steps_icon field is a select of the five marks.
- qa.py 0 failures; axe WCAG 2.1 AA clean; fit OK from 1280x720 (1280x600 overflows 66px).
- Open: confirm DERIVED Commercial Systems mark with the designer; Platinum partner tier wording.
- Rebuild: python3 module_src/gen.py (needs /home/claude/tokens/equinet-tokens.css and the design-system repo).

## Update 2026-12-09 (detail panel)
- Detail panel: equal padding, orange band as inset shadow, eyebrow row = "STEP N OF 5" + continuous node-and-line track with a halo on the current step, mirrored Previous / Next buttons, chips on one row.
- Fits without internal scroll from 1440x900 up; 1366x768 and below scroll inside the panel.

## Update 2026-12-09 (site re-sweep)
- Step taglines now match the live nav: "A shared view of what limits growth", "The case for choosing you", "Everything you say from one source", "One commercial record you can trust", "Known before the shortlist".
- Step detail copy refreshed (Diagnostic price, Positioning's four parts, three governance layers, Data's ERP feed, the three amplification channels).
- New "Around the Engine" cards in the Engine heading row: Built on HubSpot, Websites.
- (Superseded 2026-12-17) Behind the Engine was a two-column grid of six; it is now the history timeline below.
- Platinum partner tier confirmed on the home page.
- Site conflicts to raise: Engine page says the build takes four months, Pricing says a 12-week programme; single-step prices total GBP 74,000 vs GBP 75,000 for the full Engine.

## Update 2026-12-17 (history timeline replaces Behind the Engine)
- Footer zone is now "Where the Engine comes from": a chain of eight dated milestone cards (2009 founded, 2011 HubSpot partner, 2012 Eric Swain joins, 2013 first manufacturing client, 2018 EOS, 2022 manufacturing focus, 2023 Engine build begins, 2026 Engine goes live). Copy follows the About page timeline; the card's short name is derived, the page's line is the description.
- Legend "What is proven" / "What is new": the last two milestones use the pale-orange dashed focus-card style.
- Each milestone opens in the popup (kicker year + group, optional link: 2013 case study, 2026 Book an Engine Walkthrough). Pager and signal path run along the timeline.
- Walkthrough, Pricing, Our story, The team, Resources cards are gone from the graphic. Editor repeater `history_items` (0-10) replaces `behind_items`.
- Height budget retuned to `/ 81`. List and rich-text font-size reset also covers the timeline.
- About-page client stories and team were not drawn.

# website_blueprint_hero (2026-12-10)
Interactive blueprint of how the connected website (equinetmedia.com/b2b-website-design) draws on the Engine.
Same structure as engine_blueprint_hero: generator and copy in `website_src/` (`content.py` is the single copy source), output in `website_blueprint_hero.module/`.
- Map: context row = the page's framing (A parallel project / One commercial picture [focus] / Always evolving); Engine = the five steps, each detail says what it gives the site;
  the fan-out lands on the page's three pillars (What it says / knows / shows machines); Around the Engine = Built on HubSpot, Website stories;
  footer row = the six build steps (Journey Mapping to Monitoring & Improving), each tied to the Engine step it draws on.
- Copy read in Chrome from the live page on 2026-12-10; relations drawn only where the Websites page or a step page states them.
- Rules for this one: transparent background by default (colour field opacity 0), Source Sans Pro first in the stack (`'Source Sans Pro', var(--equinet-font-heading-light)`), token colours only.
- Context cards gained link fields (context_items_link_text / context_items_link).
- QA: qa.py rewritten for the popup model, 0 failures (axe WCAG 2.1 AA clean on desktop, popup, tablet, phone); panels.py: every panel fits without scroll from 1280x720 to 2560x1440; align OK 1280x720 up.
- tokens: built against the design-system repo's tokens.css (the portal copy was not reachable from the build box). Re-run gen.py against the portal file before release.
- Site points to raise: "Website content & copywriting" repeats the design & development text and says "Value Architecture" (not used elsewhere);
  the Walkthrough here promises a one-page map, the Engine page a written report rating each step; "Why work with Equinet" figures are images only;
  "Set it and forget" reads as missing "it"; Contact CTA points at /old-contact-us; the client names on the stats sit only in images.

## Update 2026-12-10 (website_blueprint_hero rebuilt as parallel tracks)
- Shape chosen from the content (equinet-interactive "Choose the shape first"): parallel tracks joined by a hub, with the loop drawn.
  The page's own argument is "a parallel project, not a sequential one", so the website build runs beside the Engine rather than under it.
  Alternative considered: the reference's side-by-side columns (perception-gap-test); rows chosen for a widescreen hero and short vertical spokes.
- Board: Engine track (dashed container, five service-mark steps) → spokes into the navy hub "One HubSpot record" (with the three pillars)
  → spokes into the website track (panel container, six numbered build steps). Monitoring & Improving's spoke is turned round, labelled "Feeds back".
- Signal path: a card lights its own track up to it, its spoke, the record, and rings the step it is linked to on the other track (.is-linked).
  Links are editor fields: steps_feeds_record (Engine) and site_steps_draws_on / site_steps_feeds_back (website). Panels write the links out
  ("Draws on", "Feeds back into", "Used on the website"), so phones and screen readers get them without connectors.
- Extras (Growth-Driven Design, Website stories, Where to start) are pills in the website track's label row.
- QA: qa.py 0 failures (popup model, cross-track path counts, both pagers, tablet, phone, no-JS, axe clean); align.py 0 issues incl. spokes centred
  and meeting the record at every size; panels.py every panel fits without scroll from 1280x720; hero fills the viewport exactly.
- Number badges use heading-colour digits in an orange square (orange--dark text is 4.01:1, short of 4.5).
- skills/equinet-interactive/SKILL.md synced with the account copy (adds "Choose the shape first").

## Update 2026-12-10 (connector alignment, both modules)
- Live render: dots and arrowheads landed past their target edges (spokes into the record, the flow into the Engine container).
  Root cause: the portal theme sizes lists (`ul, ol, li { font-size }`), so the em inside a list item differed from the em of
  its container; connectors are em-based and start inside an `li`. Reproduced in the harness: 17px off at 1600x900.
- Fix (both templates): lists and list items the module owns reset font-size / line-height / letter-spacing to inherit with
  (0,2,0) class selectors; rich-text p/ul/ol/li inherit too. No offsets changed.
- Hostile harness now styles ul/ol/li and p at body size. New conn.py audits every connector (on one line, tip 2px short of
  the dot, dot on the target edge, tab on the source edge): 0 issues at 1280x720 to 2560x1440 for both modules; it reported
  the bug on the old CSS. engine qa.py brought up to the popup model (0 failures). 1280x600 stays below the supported range.
- skills/equinet-interactive/SKILL.md: theme-proof geometry rule, conn.py in the QA pipeline, screenshot triage for em mismatches.
