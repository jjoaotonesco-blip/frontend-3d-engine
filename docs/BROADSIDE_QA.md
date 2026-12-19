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
