# Contributor / Codex instructions

This repository is the durable source of truth for frontend-3d-engine. Start with `SKILL.md` and `docs/STATUS.md`. Keep original Frontend Slides source immutable in the pinned `vendor/frontend-slides` git submodule. The original Mat source is `vendor/frontend-slides/bold-template-pack/templates/mat/design.md`. Do not reimplement or overwrite original template definitions without permission.

Use Python 3.11 and `bpy==4.5.0` through pip for CPU Blender on Linux GitHub Actions. Never assume GPU, paid APIs, or private credentials. Generate demo assets with synthetic, public non-sensitive content. Source, GLB, .blend, renders, logs and quality reviews belong in downloadable Action artifacts, not in Git history.

**Never write an approval merely because code executed.** An agent must open all real PNGs and log specific visual defects and revision changes on at least 3 successive passes for complex assets. Compare with lawful real-world references. Treat model from first CI run as a draft. Do not automatically publish a v1.0 GitHub release.

Protect editability: native PPTX shapes/text and only rasterize 3D visual layers. HTML needs local/fallback assets and advance-driven animation. PDF needs a verified page render. Validate dimensions, geometry, material presence, fonts, clipping, color contrast, and content.

If a task cannot be completed, document it as **not verified** in `docs/STATUS.md`; do not infer passing status. Do not put user data, account details, receipts or presentations in a public repo.