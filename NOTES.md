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
- Behind the Engine is a two-column grid of six: Walkthrough, Pricing, Our story, The team, JJS case study, Resources.
- Platinum partner tier confirmed on the home page.
- Site conflicts to raise: Engine page says the build takes four months, Pricing says a 12-week programme; single-step prices total GBP 74,000 vs GBP 75,000 for the full Engine.
