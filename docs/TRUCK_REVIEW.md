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

## Pass 3
Pending: repeat review, corrections and visual inspection. No stable quality acceptance before this stage.

## Quality notes
Automated Blender/GLB checks and a successful GitHub Action **do not** prove visual quality. TripoSR, Sculta and source-binary parity still require separate evaluation.