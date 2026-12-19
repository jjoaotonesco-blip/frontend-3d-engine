# Geometry engine selection

`python scripts/model_selector.py bracket --sculta ./path/to/sculta --out output/sculta`: fast technical bracket with Boolean cylindrical bore, GLB and quad-view PNG; tested **locally with Sculta 0.4.7 on Linux CPU**. Observed evaluation ≈2 ms (actual 1.84 ms, excluding process startup), 2 exported parts and a 640 px montage. This is a feasibility demonstration, not a realistic vehicle model. No binary bundled, and the original recovered Sculta distribution includes GPL-3.0 text; satisfy its actual license when packaging or redistributing.

`python scripts/model_selector.py vehicle --out output/truck`: heavyweight Blender procedural model with 4 camera PNGs, GLB, BLEND. CI tests geometry and PNG headers, but model remains an illustrative draft.

`python scripts/model_selector.py reconstruction`: explains why TripoSR is an optional unverified path. Full TripoSR CPU inference needs torch, weights, memory and timing benchmarks and should not be silently included in a reproducible default build. Install/review source licenses separately.

Selection rules use semantic object complexity. Never route a detailed vehicle or complex realism task to Sculta for speed alone; never use CPU reconstruction automatically without measured quality. Directly reuse third-party GLB only when asset authorship and redistribution rights have been checked.
