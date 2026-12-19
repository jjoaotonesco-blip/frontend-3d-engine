# Mat variants (additive, never overwrite original)
The **original Mat** is vendored unchanged at `vendor/frontend-slides/bold-template-pack/templates/mat/design.md` in the upstream submodule pinned in `.gitmodules`. Read it *in full* before adapting. The recovered v0.3 ZIP also includes that original document, but parity with the upstream commit has not yet been byte-for-byte established.

| Variant | Background | Headline | Accent | Intended use |
| --- | --- | --- | --- | --- |
| Mat Original | #232E26 | #F0E8D2 | #C07030 | Distinctive cover/closing |
| Mat Light | #F7F6F1 | #232E26 | #C07030 | Institutional explanations |
| Mat Industrial | #202A29 | #F5F2E9 | #D17833 | Safety, heavy equipment |
| Mat Technical | #EDF0ED | #1E2820 | #C07030 | Technical diagrams, annotations |
| Mat Editorial | #232E26 | #F0E8D2 | #C07030 | Section openers |

All variants inherit Mat's Bricolage Grotesque / DM Sans / DM Mono roles, restrained accent, strong oversized headings, and editorial negative space. Maintain minimum 24 px body text on the 1920×1080 slide stage; captions 20 px minimum; contrast WCAG AA or better. Never turn every slide into repeated tiles. Reserve 3D for assets that explain spatial relationships, machinery, hazards or procedures.

Each final deck requires an explicit layout specification with text boxes and assets. Export HTML with Three.js/GLTFLoader, PPTX with editable native text and vector shapes plus static 3D render, PDF from captured slides. Never claim HTML -> PPTX is automatically editable without a mapping layer.