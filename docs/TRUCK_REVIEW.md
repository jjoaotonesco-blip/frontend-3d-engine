# Actual truck visual review — iteration log

## Reference targets
- DAF XG manufacturer photograph: https://www.daf.nl/nl-nl/nieuws-en-media/news-articles/nl/2023/transportbedrijf-g-de-kruijf-prijst-daf-xg
- Wikimedia Commons Volvo FH with box semi-trailer: https://commons.wikimedia.org/wiki/File:Volvo_FH500,_Turku,_2019_(01).jpg
Reference photos are used for critique only, not copied into assets.

## Pass 1 — 2026-12-19, Actions run 50483176118 (inspected all four PNG files)
Files: `front.png`, `side.png`, `rear.png`, `isometric.png`. Source first procedural truck commit `0907bf5`.
- **Iso:** toy-like slab cabin, plain cuboid trailer, overly prominent evenly spaced ribs; wheels look undersized and casually placed.
- **Side:** too many tractor axles and trailer axles spread too far forward instead of rear three-axle bogie. Cab window is a bright, flat strip.
- **Front:** vertical facade and an undersized louvred grille; headlamps nearly invisible. Vehicle distant in frame.
- **Rear:** doors, locking bars and bumper visible, but limited scale/detail and poor framing.
- **Reference comparison:** actual DAF and Volvo show sloped / sculpted cabin aerodynamics, meaningful lower fascia/LED lighting and a compact group of 3 trailer axles at the rear.
- **Action taken:** commit `56eab38` modifies cab loft silhouette, sloped front glazing, axles 2+3, more substantial grille/lights, restrained trailer panel seams, fenders and reflective color.
- **Result status:** first truck **rejected** aesthetically; second generated model pending real render review.

## Pass 2 — 2026-12-19, Actions run 50483524610 (all four PNGs opened)
- Render and GLB generation succeeded. CI marked this run failed because the validator still expected the old `cab outer shell` semantic name; fixed in commit `3924d701`, next workflow completed successfully in run 50483685826.
- **Iso:** sloped windshield and blue-green cabin improve from pass 1; still clearly toy-like, wheels simplistic and flat, trailer too unadorned.
- **Side:** proper 2 tractor axles + 3 compact rear semitrailer axles; significant improvement over widely spaced original. Insufficient trailer underrun rails and fairing; side glazing too rectangular.
- **Front:** front panel still too featureless and under-detailed relative to manufacturer references. Windshield giant dark rectangle. Too much negative space from uniform orthographic framing.
- **Rear:** doors and bars present but renders tiny at full image width; no visible trailer construction complexity.
- **Action taken:** commit `40b354bb` adjusts paint to deep metallic sea green, refines fascia and doors, adds waistline/underrun guards, improves frontal cameras, adds both transparent and opaque studio isometric PNG.
- **Status:** second model **not approved** on visual quality; a further render and evaluation is required.

## Pass 3 — 2026-12-19, Actions run 50483784509 (all views inspected)
- Render/geometry validation passed; a new opaque `isometric-studio.png` image was inspected alongside the transparent front, side, rear and isometric outputs.
- **Iso/studio:** muted blue-green cab and proper side-underrun construction are clearer. Wheel rims still look like solid discs; vehicle has overly simple, toy-like panel structure relative to the photographed DAF XG/Volvo FH.
- **Front:** the new tighter camera frame clips the top of the trailer and lower vehicle at the image edges; technically unacceptable for presentation export.
- **Rear:** rear view also visibly clipped at the top/bottom. Rear doors remain simplistic.
- **Side:** consistent full truck silhouette; three rear trailer axles and side guards now visible. Headlamp face, tires and recessed hubs remain under-modeled.
- **Action:** commit `478f6663` adds actual recessed dark wheel wells and metallic rim rings, reduces camera zoom to fit front/rear, adds rear cargo hinges, and implements a PNG alpha bounding-box regression check (strong foreground pixels) to detect crop automatically.
- **Quality conclusion:** three distinct real visual-review passes with substantive source revisions were completed. The procedural model still does **not** meet the premium realism criterion. It is an improved illustrative draft; v1.0 remains blocked. Fourth corrective render pending test.

## Quality notes
Automated Blender/GLB checks and a successful GitHub Action **do not** prove visual quality. TripoSR, Sculta and source-binary parity still require separate evaluation.
## Pass 4 — 2026-12-19, Actions run 50484291768: framing gate PASSED
- Read all four 960×540 PNGs and studio isometric PNG. The stronger alpha bounding-box regression passed.
- Real measured foreground bounds (x1,y1,x2,y2): front (342,71,618,501); side (106,148,866,415); rear (342,106,618,499); iso (126,54,846,491). No image edge clipping.
- End elevations are now safely framed and rear 3-axle arrangement is clearly visible in side/iso. Machined ring wheel details and side underrun rails are recognizable.
- **Unresolved realism defects:** front grille resembles generic horizontal bars; windshield and side windows have weak glazing-depth cues; wheel arches/tires still simple; trailer roof/panels are flat; suspension details minimal; materials/lighting read as clean diagrammatic rather than manufacturer-level photo realism.
- **Technical conclusion:** 4-view files and GLB/BLEND approved for **illustrative SST diagrams** only. **Premium truck model acceptance remains failed**. Do not tag stable v1.0.
