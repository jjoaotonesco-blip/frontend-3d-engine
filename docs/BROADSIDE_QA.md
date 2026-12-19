# SST Broadside 3D — real visual review and limitations (2026-12-19)

## Design and provenance
Original new procedural geometry in this repository. No third-party meshes redistributed. The Broadside presentation follows the recovered original design specification: ink #111111, orange #E85D26, cream #F0ECE5, Barlow heavyweight headings, IBM Plex Mono chrome.

## Cargo-load review
- Revision 1: pallet, cartons, lashing straps and ratchets. Produced and reviewed hero and side renders.
- Revision 2: carton labels and translucent film. Rendered review revealed film as an opaque white/grey surface hiding labels.
- Revision 3: additional carton scoring and webbing details; reviewed hero/front/side/top. Opaque wrap problem remained.
- Revision 4: corrective removal of the full-film box, replacement with narrow edge strips and fine circumferential seams. Renders inspected and labels visible again. Remaining issue: film strips can look like rigid rods, and the assembly is illustrative not a certified tie-down geometry.
- Successful fourth-pass Blender CI: https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/50492434441

## Forklift review
- Revision 1: counterbalance chassis, safety cage, tires, operator station, animated carriage and fork blades.
- Revision 2: mast guide rollers, roof grille and tire traction.
- Revision 3: hydraulic pipes and dashboard details. Viewed front/rear/side/hero; rear top of mast was cropped.
- Revision 4: corrected rear/frontal orthographic framing and added amber beacon, operator lights, rear work lights and machine plate. Reviewed all four views; mast is now visible.
- Successful fourth-pass Blender CI: https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/50492516898

## Truck
Original v4 is reused. Previous four-view framing and geometry validation passed. Not photorealistic; trailer doors remain non-articulated.

## Presentation architecture
Eight chapters. Persistent Three.js renderer, GSAP camera trajectories and editorial wipes, contextual interactive hotspots, checkable review, navigation via arrows, swipes and wheel. No simple click-and-spin orbit viewer. Locally bundled GLB, Three.js and GSAP are the intended deployment. Static image fallback when WebGL is unavailable.

## Training limitations and release gates
The 3D units are educational illustrations. No actual forklift load chart, vehicle technical approvals, engineering lashing calculations, or legal compliance certification have been established. Labels and checkpoints do not substitute workplace-specific procedures or applicable legal requirements.

Passing image header tests and JavaScript syntax is insufficient for release: browser QA (Chrome Android, desktop, responsive layouts, WebGL and fallback, GSAP, animations and hotspots) must be performed separately. The original complete uploaded SST deck was previously inaccessible, so the eight chapters are an independent demonstration rather than a full-source transcription. Additional realism work should focus on texture authoring, real film transparency and a hinged trailer interior.

## Trailer cutaway actual review
- Revision 1: load rails, cargo floor, six lashing eyes, tridem suspension and independent rear-door hinges. Rendered five angles.
- Revision 2: near-side cutaway sill, individual tread blocks. Real five-view render inspected.
- Revision 3: hubs, cargo mounting and door hardware. Examined hero/side/rear/roof/open-door renders; the open door view was clipped and landing supports were missing.
- Revision 4: corrective camera orthographic enlargement (open-door view now includes both leaves), retractable support landing legs, cranking gear, scuff battens, cargo floor edges. All five renders inspected; model remains a technical cutaway, not a fully enclosed real photographic trailer.
- Successful fourth-pass Blender CI: https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/50493408262

## Browser QA gate
- A dedicated Chromium Playwright gate now exists at scripts/smoke_broadside.mjs and is run in broadside.yml after packaging. It requires the complete runtime (Four model GLBs + local Three.js + local GSAP), tests navigation, hotspots, checklist, desktop and 390x844 responsive screenshots.
- Treat the CI check as authoritative only when it passes; the local container browser returned ERR_BLOCKED_BY_ADMINISTRATOR for both localhost and file paths.
