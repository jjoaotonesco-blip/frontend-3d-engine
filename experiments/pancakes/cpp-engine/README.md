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

## Next stages (not implemented)
1. Validate numerical quality against analytic or controlled cases and increase resolution.
2. Upgrade to 3D with physically calibrated constitutive model, pressure stabilization, flow emitter, and robust obstacle collision.
3. Reconstruct cohesive fluid surface from particles and add a real ray tracer (transmission, absorption, lighting, depth of field).
4. Render a 3-second sample, review frames, then 20-second 1080p/30 fps film.

The description of the earlier Opus demonstration is not evidence that this code matches its proprietary implementation. The older Blender/Man­taflow attempts, renders and gallery are preserved separately.
