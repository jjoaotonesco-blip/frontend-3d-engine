# SST Broadside 3D — instructions and evidence

## Open the interactive presentation

1. Download the GitHub Actions artifact named **sst-broadside-3d-offline** from the latest successful run of **Build cinematic SST Broadside**.
2. Extract its ZIP into a folder.
3. In that folder run: python -m http.server 8000
4. Open http://localhost:8000 in Chrome, Firefox or Edge.

A web server is required for the packaged version because GLTFLoader fetches local GLB files through HTTP. The package contains local copies of Three.js, GLTFLoader, GSAP and all geometry, so it does not depend on third-party 3D CDNs. Google Fonts are optional; the interface has fallback system fonts.

The mobile single-HTML packaging variant in the conversation embeds all GLBs and fallback images inside the HTML and loads Three.js and GSAP from CDN; it can be opened as a file with Internet access, subject to mobile browser file security.

## User interaction

- Next/previous: arrows in footer, arrow keys, PageUp/PageDown, swipe left/right, or vertical mouse wheel.
- Each chapter repositions the cinematic camera and optionally starts its own original GLB animation.
- Click numbered hotspots for SST training explanations. No manual rotation/orbit controls.
- Complete the five-point review on the last chapter.

## 3D scene sources

- engine/truck.py, exported truck.glb (existing v4 silhouette; illustrative).
- engine/secured_load.py, exported secured-load.glb, BLEND; wrapped pallet and independent animated ratchets.
- engine/forklift.py, exported forklift.glb, BLEND; articulated mast and forklift carriage.
- engine/trailer_cutaway.py, exported trailer-cutaway.glb, BLEND; articulated twin doors, cutaway interior and lashing rails.

## Tests

- scripts/validate_load.py, scripts/validate_forklift.py, scripts/validate_trailer.py: asset signatures, expected names and PNG dimensions.
- scripts/smoke_broadside.mjs: Chromium WebGL loading, next slide, hotspot, visual screenshots, final checklist, viewport 390x844.
- docs/BROADSIDE_QA.md: real visual four-pass corrections and remaining limitations.

Educational SST illustration. Not suitable as a regulatory compliance or mechanical capacity certification. Confirm all workplace-specific procedures before use in an actual training program.
