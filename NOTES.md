# Checkpoint: engine_blueprint_hero, service-mark step icons (2026-12-09)
- Step cards use the five design-system service marks (diagnostic, positioning, systems, data, amplification), 40px tile, orange when on the signal path.
- steps_icon field is a select of the five marks.
- qa.py 0 failures; axe WCAG 2.1 AA clean; fit OK from 1280x720 (1280x600 overflows 66px).
- Open: confirm DERIVED Commercial Systems mark with the designer; Platinum partner tier wording.
- Rebuild: python3 module_src/gen.py (needs /home/claude/tokens/equinet-tokens.css and the design-system repo).
