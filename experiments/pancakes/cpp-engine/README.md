# Standalone honey simulation — C++ prototype
This folder starts the **independent-from-Blender** engine experiment. The initial prototype implements a deterministic **2D** quadratic B-spline particle-to-grid/grid-to-particle material point method (MLS-MPM/APIC style): 400 particles, simple weakly-compressible pressure and viscous stress, gravity, collision against a simplified pancake silhouette, and numerical checks.

Build and run:
```bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -Werror honey_mpm.cpp -o honey_mpm
./honey_mpm output
```
Generates frames `frame_0.ppm`–`frame_4.ppm` and `stats.json`. These frames are debug particle plots, **not photorealistic renders** and not surface reconstruction. No image assets or Blender dependency.

## Validation
- Compiler warnings are treated as errors.
- Deterministic particle count, finite positions and velocity bounds.
- Downward center-of-mass motion and non-penetration check for simple collision plane.
- File outputs tracked by GitHub Actions.

## 3D numerical proof (experimental)

`honey_mpm3d.cpp` extends the B-spline/APIC particle transfers to a **40³ grid** with **1,728 particles** and **3,600 substeps**. The collision surface is a simplified analytic domed pancake; 3D grid collision activation is explicitly counted. The model uses approximate weakly-compressible pressure and viscous stress; it is **not calibrated real honey**, a stable rope-coiling solver or a finished advertisement.

Run the 3D solver and extract a continuous surface:

```bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -Werror honey_mpm3d.cpp -o honey_mpm3d
./honey_mpm3d proof3d/particles
python -m pip install numpy scipy scikit-image Pillow
python reconstruct_surface.py proof3d/particles proof3d/surface
```

The 3D solver emits 5 particle CSVs, OBJ point clouds and numeric stats. The Python step uses a smoothed particle density and marching cubes to emit 5 *continuous* triangle mesh OBJs and 5 PNG previews using a simple CPU isosurface marcher with diffuse/specular shading. These previews are **not a ray tracer or refractive/transmissive honey render**. Both stages are tested in `.github/workflows/pancake-cpp-3d.yml`.

## Continuous emitter (new experiment)

The separate `honey_emitter3d.cpp` uses the 3D quadratic B-spline/APIC grid with a **continuous deterministic source** (163 emission batches / 3,423 particles), gravity and collision against the same simplified pancake dome. It simulates 0.768 seconds and writes 5 particle CSV snapshots and JSON metrics. It does **not** overwrite the previously verified 3D drop test.

`reconstruct_emitter.py` extracts five Marching Cubes isosurfaces (OBJ), then produces five 600 × 600 fixed-camera PNG visualizations with simplified pancake discs for context. The preview has a **continuous amber vertical column**, but it does not yet spread and coil like real syrup. The 76,902 grid collision events are a numerical diagnostic, not validation of physical viscosity, pressure calibration or wetting.

Run standalone:

```bash
g++ -std=c++17 -O2 -Wall -Wextra -Wpedantic -Werror honey_emitter3d.cpp -o honey_emitter3d
./honey_emitter3d emitter-output/particles
python -m pip install numpy scipy scikit-image Pillow
python reconstruct_emitter.py emitter-output/particles emitter-output/surface
```

GitHub Actions workflow: `.github/workflows/pancake-honey-emitter.yml`; validated run [51321879311](https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/51321879311).
The preview PNG/OBJ and JSON metrics are durably archived in `experiments/pancakes/gallery/assets/cpp-engine-emitter/`.

## Contact spreading and edge runoff experiments

- `honey_wetting3d.cpp`: adds a contact-band tangential velocity approximation plus partial slip to the continuous emitter. Successful [GitHub CI 51323994216](https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/51323994216) simulated 0.96 s and 3,423 particles; final contact radius 0.056917 (versus 0.030477 before adjustment), 101 particles beyond 0.045 radial threshold, and no runoff. Diagnostic images/models archived under `gallery/assets/cpp-engine-wetting/`.
- `honey_runoff3d.cpp`: an **isolated near-rim source** to test gravitational overflow. Successful [GitHub CI 51324476839](https://github.com/jjoaotonesco-blip/frontend-3d-engine/actions/runs/51324476839) simulated 1.32 s and 4,074 particles: 874 ended outside pancake radius and below its top height. The last archived image shows a coarse amber ribbon descending the edge. Frames/meshes/stats in `gallery/assets/cpp-engine-runoff/`.

Neither is physically calibrated honey. The contact spreading is a heuristic model; the pancake is an analytic obstacle, and the rendering has no true refraction or subsurface optics. No finished 3-second cinematic test or 20-second film has been rendered through this C++ pipeline.

**Next:** improve dynamic surface boundary conditions, viscosity and cohesion, validate mass / momentum conservation and realistic wetting/runoff against a reference, then improve surface extraction and implement a refractive light-transport renderer. Avoid claiming photorealism based only on counters.


## Next stages (not implemented)
1. Validate numerical quality against analytic or controlled cases and increase resolution.
2. Improve 3D physical fidelity: pressure stabilization, material calibration, flow emitter and robust obstacle collision.
3. Refine the coarse Marching Cubes surface and implement a true ray/path tracer (transmission, absorption, lighting, depth of field).
4. Render a 3-second sample, review frames, then 20-second 1080p/30 fps film.

The description of the earlier Opus demonstration is not evidence that this code matches its proprietary implementation. The older Blender/Man­taflow attempts, renders and gallery are preserved separately.
