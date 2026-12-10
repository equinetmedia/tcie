---
name: "equinet-interactive"
description: "Build interactive, responsive Equinet blueprints and hero modules for HubSpot CMS in any infographic shape (hub, loop, parallel tracks, comparison, ladder, quadrant, chain) with cards, detail panels and popups; on-brand, token-only, WCAG 2.1 AA, tested at laptop sizes."
---

# Equinet interactive blueprints

Builds full-width, responsive HubSpot modules that behave like the Equinet infographics but can be explored: cards open
a detail panel, steps link into a flow, phones get a step explorer. Reference implementations in the
`equinetmedia/tcie` repo (`NOTES.md` logs both): `module_src/` → `engine_blueprint_hero.module/` (chain with a fan-out)
and `website_src/` → `website_blueprint_hero.module/` (parallel tracks joined by a hub, with a feedback loop and
cross-track links set by editor fields). Read `NOTES.md` and the generator before building a new one. Reuse its machinery (generator, `content.py` copy source, card state
model, popup, pager, QA scripts), never its layout: the reference shows one shape, and the diagram's shape comes from
the content (see "Choose the shape first").

## Ground rules

- Persona and standards: expert HubSpot CMS developer; semantic HTML5, CSS3, modern JS, HubL; WCAG 2.1 AA; clean
  commented code; editor-friendly `fields.json` (grouped fields, help text, smart defaults, repeaters).
- Client Equinet, token prefix `equinet`. Line 1 of `module.html` is `{{ require_css(get_asset_url("/modules/tokens.css")) }}`
  (confirm the path with the user). Consume tokens as `var(--equinet-x, fallback)`; never declare `:root` brand tokens.
  Only colours, sizes and radii that exist in `tokens.css`; if one is missing, use the nearest token and say so.
- Five files: `module.html`, `module.css`, `module.js`, `fields.json`, `meta.json`. Root class = the module name.
  Decorative extras (motion, any added connector) get an editor toggle in the Styles tab, on by default.
  Default copy lives in `fields.json`; keep copy in one source file (`content.py`) and generate everything from templates.
- No JS must still show every panel's content (progressive enhancement). Honour `prefers-reduced-motion`.
- Use the five service marks (diagnostic, positioning, systems, data, market amplification) from the design system for
  Engine steps, inlined as SVG. The Commercial Systems mark is derived: flag it for the designer.
- Content: sweep the live site (equinetmedia.com) before writing or changing copy; match step taglines to the live
  navigation. Raise site inconsistencies with the owner; never draw them into the graphic.

## Choose the shape first

The reference repo draws one recipe (focus → chain → fan-out to outcomes). It is one of sixteen, not the default.
Before any build:

1. Read the content and name what it is doing: a sequence, one thing serving several uses, a loop that feeds itself,
   two things side by side, parallel tracks, a rise, two dimensions, inputs consumed by a process, a trap.
2. Pick the matching recipe from the shape table in `skills/equinet-infographic/SKILL.md` §1 (reference SVGs in
   `assets/infographics/`). Open the reference and rebuild its geometry with this skill's cards, connectors and states.
3. State the choice and the reason in the plan, with one alternative considered. If it is the same shape as the last
   interactive graphic, say why the content really has that shape.
4. A page usually holds more than one shape. The dominant one is the board; secondary ones (a comparison, a loop) go
   in a board zone of their own or as small static infographics inside a popup, never as more cards in a row.

Interactivity per shape (same card state model and popup everywhere):
- Chain: steps are buttons with the pager; the signal path lights the chain up to the selected step.
- Hub: the navy hub is static unless it has a panel; spokes are buttons; the path lights hub → selected spoke.
- Loop: ring cards are steps; the pager wraps; the path runs round the ring to the selected card.
- Parallel tracks / same method in two settings: two rows of step cards; selecting a card lights its own track and the
  cross-connector to the card it draws on in the other track.
- Two sides compared: each side is a container; rows are buttons; an `absent` box stays static.
- Ladder or stages: rungs are steps; the current rung is navy.
- Quadrant: each quadrant is a button; navy marks the ground held.
Phone: every shape becomes a stacked explorer; spokes and fan-outs become a left rail, as the infographic phone
builders do.

## One state model for every card

- Default: light card, hairline between name and description, muted description, pale kebab ("•••").
- Hover, keyboard focus and selected (`aria-expanded="true"` or `.is-selected`): the same dark night card, orange-light
  name, white description, night-600 hairline, orange kebab, glowing orange icon tile. The selected card never gets its
  own style. Write every selected-state selector as `:is([aria-expanded="true"], .is-selected)`.
- Gate hover on `(hover:hover) and (pointer:fine)`. Focus ring is visible and 3:1.
- Icon tiles at rest are black (`color-black`); orange only on hover, focus and open. Step track: current step amber
  with an orange ring, others black, connecting line orange up to the current step.
- Cards are buttons with `aria-expanded` and `aria-controls`; panels are labelled regions.
- Selection and the popup are separate states on desktop. `.is-selected` marks the chosen card and survives closing the
  popup; `aria-expanded` reports only whether the popup (panel) is open, so a closed popup reads as collapsed.

## Spacing (em-based, 1:1 at 16px)

- Card padding 1.5em. Name → hairline → description gap 1.25em, the hairline centred in it. Line heights 1.3 names,
  1.45 descriptions. Anything tighter reads as cramped on a laptop.
- Detail panel (popup): padding about 32 top and 36 sides, 28 bottom. Order: tile + kicker + title; step track of marks;
  description; labelled "What it involves" chips (label 1em above the chips); link; Previous / Next pinned to the foot.
  Share spare height evenly between blocks (minimum gap as padding, `margin-top:auto` on each block) so there is never
  one void above the pager. Hide the chips label visually (never from screen readers) only under about 420px panel height.
- Connectors follow the Equinet language: port tab, line, arrowhead, node dot; orange once the signal path has reached it.
- Geometry is theme-proof. Connectors, gaps and spokes are em-based, so everything a connector crosses must share one em.
  Portal themes size lists (`ul, ol, li { font-size: 16px }`), which changes the em inside a list item but not in its
  container: a spoke or flow starting in an `li` and ending on a container or hub lands off its edge (17px at 1600 wide,
  2026-12-10). Reset `font-size`, `line-height` and `letter-spacing` to `inherit` on every list and list item the
  module owns, with class selectors (0,2,0) so no `!important` is needed and chips keep their own size, and reset
  `p, ul, ol, li` inside rich text the same way. Never set a font size on an element a connector is measured across.
- A connector that crosses a bordered container adds the border to its length (`+ 1px`), or its dot stops short.

## Desktop frame: full-width board, footer navigation, popup detail

Preferred desktop pattern (≥1280). It replaces the earlier side-column + flow-line layout, so do not build a flow line.

- The board (whatever shape was chosen) uses the full frame width so the graphic can be as large and spaced out as
  the viewport allows. Secondary links ("Behind the Engine") become a footer navigation row: hairline top border, small
  tracked label at the left, then equal-width compact row cards in one line (icon + name, kebab and description hidden,
  min target 44px). Keep the same card state model.
- The detail panel is a popup, not a column. Use a native `<dialog>` with the `open` attribute in the markup (so no-JS shows
  every panel). On desktop JS calls `showModal()` when something is selected, so it renders in the top layer (a plain
  `position:fixed` inside the frame breaks under the root's container/containment). Below 1280 call non-modal `show()` so
  the panel stays inline under the card. Nothing is selected on load on desktop; tablet and phone keep their defaults.
- Backdrop: `dialog::backdrop` with `backdrop-filter: blur(10px)` over a token colour tint (night at ~30%), plus an
  `@supports not (backdrop-filter…)` fallback with a stronger tint. Popup about 40em wide, top accent bar, `max-height`
  with internal scroll, short entrance animation (off under reduced motion).
- Close: a first-child 44px+ circular close button (`autofocus`, visible only when the dialog is `:modal`; hide it
  otherwise or its SVG renders unsized on tablet), Esc via the `close` event, click on the backdrop (pointer outside the
  dialog rect). All routes call one `closeDetail()`. Closing NEVER clears the selection: the card stays in its active
  state (dark card, lit signal path, `.is-selected`) and focus returns to it. Implement with a `dismissed` flag: the
  popup is wanted when `current && !dismissed`; `closeDetail()` sets `dismissed = true`, sets that card's
  `aria-expanded` to false and calls `syncDialog()`; `select()` resets `dismissed = false`, so clicking the card again,
  arrow keys or the pager reopen it. Only crossing a breakpoint or `select(null)` clears the selection.
  Guard the `close` handler with a `syncing` flag so programmatic closes do not re-enter. Set the dialog's accessible
  name to the selected panel's title; the step pager lives inside the popup.
- Editor field: a `close_label` text field ("Close details") for the button's accessible name.
- Test: open each card kind at 1366x768 and 1536x864; confirm the popup is fully in view, Esc / close / backdrop each
  close it, focus returns to the card and the card keeps its dark active state, clicking it reopens the popup, tablet and
  phone show no close button, and the no-JS state shows all panels.

## Responsive model

- Desktop (≥1280): one em-scaled frame sized from container width and viewport height, with a header-offset field in
  the Style tab. Text is `max(small floor, Xem)` with NO upper cap so it keeps growing on wide screens. Floors: body about
  11px, labels 10px. High floors cause wraps such as "ST EP 1" on laptops.
- Tablet and phone: re-layout, not shrink. Phones get a step explorer; the detail opens under the selected card.
- Short screens: use a container query on the detail slot for compact rules, and give those rules enough specificity to
  out-rank the later desktop rules.

## Build and test loop

1. Gather content and the site sweep; choose the shape ("Choose the shape first") and say why; settle the output;
   then build, reusing the templates' machinery. `align.py`, `pix.py` and the signal-path counts in `qa.py` assume the
   chain: adapt them to the chosen shape rather than bending the shape to pass them.
2. Generate, then run the QA pipeline from the module's source folder: structural QA (`qa.py`), alignment (`align.py`),
   fit (`fit.py`), panel overflow (`panels.py`), connector geometry (`conn.py <root class> <preview.html>`: tab, arrowhead
   and dot on one line, the tip 2px short of the dot, the dot centred on the target edge and the tab on the source edge,
   at every desktop size), pixel checks, axe, plus no-JS and hostile-theme (`--nojs`, default harness) runs. The hostile
   harness styles `ul, ol, li` and `p` at body size as well as buttons and links: a geometry check that passes only on a
   clean page proves nothing. When a new theme rule breaks a live render, add it to the hostile harness first.
3. Test at 1280x720, 1366x768, 1440x900, 1536x864, 1600x900, 1920x1080, 2560x1440 and the phone sizes. Check page
   overflow and each panel's `scrollHeight - clientHeight`. The owner's browser chrome makes the viewport 100-150px
   shorter than the screen, so laptop sizes matter most.
4. Look at screenshots before reporting. A bulk edit must only touch what it names (a regex over `max(Npx, Xem)`
   once thinned connectors as well as text): restrict text-size edits to `font-size` declarations.
5. Deliver the module zip plus a close-up screenshot; commit and push to the repo with the attribution lines.
6. Be plain about what is not verified: live HubSpot, real screen readers, Safari and Firefox.

## When the user sends a screenshot

Treat it as the live render. Compare it with the intent, name the root cause (container width, a text floor, a
specificity clash, a hidden sibling, a theme style the harness lacks) and fix only the affected rules. Do not tune
values by eye without measuring. Dots or arrows off their edges by the same amount everywhere point to an em mismatch
between a list item and its container (a theme font size): reproduce it in the harness, add that theme rule to the
hostile harness, then fix the cascade, never the offsets. Check every module built from the same templates: they share
the bug.