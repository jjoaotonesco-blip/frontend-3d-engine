# Licensing and provenance

- Recovered `frontend-slides-3d-v0.3.zip` root `LICENSE`: MIT, Copyright (c) 2025 Zara Zhang.
- Upstream [Frontend Slides](https://github.com/zarazhangrui/frontend-slides), pinned to `9906a34d640d2111f724544cbc50f7f130569ae1`, advertises MIT license. Keep its original license and attributions. A git submodule avoids copying or altering its templates.
- Three.js and PptxGenJS bundled in the recovery archive have MIT LICENSE files. GSAP's redistributed file had no adjacent license in that archive; use npm install with license verification rather than republishing that bundled copy. Confirm use and redistribution conditions for any other assets.
- Blender's bpy Python wheel is **not** stored in the repository; install at runtime according to its upstream license.
- No automatically scraped 3D model or visual reference is licensed for redistribution merely because it is publicly viewable. Record specific asset URL, author, license, download date, alterations and usage rights in future asset manifests.
- The v0.3 ZIP is treated as an input artifact; not publicly committed until provenance and redistribution have been reviewed.
- Sculta 0.4.7 was tested locally using the recovered archive's x86_64 executable. The recovered `engine/LICENSE` contains GPL-3.0. The optional CLI executable is not checked into this repository; separate deployment must comply with its license and include notices/source obligations as applicable. Sculta model script itself is original demonstration geometry.
- Optional TripoSR CPU reconstruction is **not** a production dependency; no pretrained weights or large GPU/CPU binaries are committed.
