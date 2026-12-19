---
name: frontend-3d-engine
description: Design and validate premium presentations with original Frontend Slides Mat templates, Blender 4.5 CPU assets, Three.js and editable static exports.
---
# Frontend 3D Engine — development skill

## Read order
1. Read `AGENTS.md`, `docs/STATUS.md`, `docs/MAT_VARIANTS.md`, and `docs/LICENSES.md`.
2. Run `git submodule update --init --recursive` and read `vendor/frontend-slides/SKILL.md`, the original `bold-template-pack/templates/mat/design.md` **in full**, then `STYLE_PRESETS.md`. The pinned upstream source is preserved, not modified.
3. Review `engine/truck.py`, `scripts/validate_assets.py`, all currently available artifacts, and the original v0.3 archive if present. Do not equate this upstream checkout with an exact copy of the recovered ZIP.
4. Follow design criteria: visual hierarchy, precise composition, editable text, professional content, restrained motion, accessibility and reduced motion.
5. For complex modeled assets require actual reference images, silhouette/proportions, semantic decomposition, Blender Python scene, front/side/rear/isometric renders, a written *visual review* of PNGs and at least three real iterative improvement cycles. A CI pass is **not** visual approval.
6. Use CPU-only `bpy==4.5.0` with Python 3.11 for Blender; avoid direct Blender downloads (known HTTP 403). Optional engines Sculta and TripoSR are exploratory only. Never make them required for main workflows.
7. For HTML use pinned local npm packages Three.js, GLTFLoader, GSAP. Use canvas-based model in a designed composition with still-image fallback. Advance-driven animations; no unrequested perpetual spin.
8. For PPTX use PptxGenJS, preserving editable headings, descriptions and annotations. Flatten 3D only. For PDF render slides without clipping and inspect them.
9. For public Actions, use synthetic SST material only, never confidential presentations or credentials.

## Reproducible commands
```bash
git submodule update --init --recursive
python3.11 -m venv .venv && . .venv/bin/activate
pip install --only-binary=:all: bpy==4.5.0
python engine/truck.py --out output/truck --samples 24 --resolution 960
python scripts/validate_assets.py output/truck
npm install --no-audit --no-fund
npm run export
```

## Acceptance gates
No stable v1.0 until: validated remote Actions, reference-based three-pass visual critique, visually convincing truck compared to legal references, preserved Mat source, browser-tested interactive 3D, editable PPTX checks, PDF/HTML slide inspection, and full example. The current development state is tracked in `docs/STATUS.md`.