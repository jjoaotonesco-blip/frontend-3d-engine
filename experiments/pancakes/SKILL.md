---
name: photoreal-food-cgi
description: Produce photorealistic procedural food renders using Blender, verifiable render evidence and iterative visual inspection.
---
# Food CGI production skill
## Objective and limits
The target is a plausible editorial food photograph constructed solely from code. Do not equate aesthetically pleasing with photographic realism. Distinguish hand-animated syrup curves from a viscosity solver; never claim CFD without simulating and verifying it.

## Reference and inspection gates
1. Establish visual target: irregular porous pancake edges, uneven Maillard browning, matte sponge-like surface, slightly translucent syrup, grounded contact shadows, controlled speculars, macro-like framing.
2. Build small independent Python modules for procedural geometry, PBR node materials, studio lighting/camera, and a static still orchestrator. Use a deterministic seed and named objects.
3. Before expensive rendering validate with a Python syntax compile and small preview at 512×288, 16 samples.
4. Save .blend scene and at least four camera views (hero, front, side, three-quarter); export a separate clean GLB if technically feasible. Keep view settings, camera positioning and seeds documented.
5. Produce hero 1920×1080 with CPU Cycles, denoising and 64–128 samples only after preview. Keep artifact size reasonable and upload outputs even on partial failures.
6. Read actual job logs and artifacts. Review generated frames visually, note plastic appearance, clipping, disconnected shadows, jagged surface, texture scale and composition. Repair and rerender; three inspection passes are target for a complex asset.
7. Do not claim final photographic fidelity without human or visual inspection. A green CI status is not photographic validation.

## Material engineering
- Use shader Noise, Voronoi, ColorRamp and Bump to create toasted gradients, pores and crumb texture, not repeated painted spheres.
- Keep microbump realistic: bump distance below 0.06 scene units and roughness 0.7–0.95.
- Scatter subtle seeded vertex geometry distortions; avoid perfect symmetric pancakes and uniform layers.
- Syrup: IOR ~1.47, variable amber absorption, transmission and low roughness. Do not turn syrup into opaque orange plastic.

## Cinematography
- Three area lights with warm key, controlled rim and broad cool fill; warm neutral environment and realistic soft shadows.
- Prefer 65–100mm perspective lens, intentional shallow DOF with focal target at the pancake surface.
- Keep product in frame at all required aspect ratios; no text in CGI until composition is accepted.

## Execution and delivery
Work on isolated branches, never modify presentation assets or merge experiments to main without explicit approval. Use pinned bpy 4.5.x in Actions. Link the exact run/artifact and state remaining defects. Follow repository AGENTS.md and root SKILL.md.
