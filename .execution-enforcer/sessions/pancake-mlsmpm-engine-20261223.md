# Pancake CGI — standalone C++ fluid engine migration
- Session ID: pancake-mlsmpm-engine-20261223
- Title: C++ MLS-MPM fluid solver, numerical proof, and own renderer
- Updated: 2026-12-23 UTC
- Status: active
- Repository: jjoaotonesco-blip/frontend-3d-engine
- Branch: experiment/pancake-honey-film
- Baseline HEAD: 92fa866d470d0a0a0f0971b45590013fc4e95cae
- Legacy task state: TASK_STATE.md; earlier Blender session: .execution-enforcer/sessions/pancake-honey-film-v4-20261223.md. Both preserved.
- Objective: replace unverified Blender Mantaflow proof with isolated deterministic C++ MLS-MPM approach for pancake/honey advertisement; eventually own ray-tracing renderer, 20 s cinematic film, gallery.
- Constraints: no main merge, no unrelated presentation assets, do not erase V1–V4.1 assets or workflows, CPU GitHub Actions feasible; distinguish physical approximation from photoreal results. User approved migrating method based on reported independent reconstruction; exact original Anthropic implementation unverified.
- Observed pre-migration: V4.1 preview archived and visually inspected; Blender Mantaflow workflow runs 51317758609 and 51317784292 failed with zero jobs and zero artifacts (likely YAML syntax trigger/schema parse, not proven). Do not rerun without diagnosing. Earlier film is animated geometry, not physics.
- Acceptance gate: compile C++ with warnings and sanitizer where practical; deterministic test of finite particles/non-negative masses, downward gravity, floor collision, non-empty frame output; output inspectable PNG and numeric stats; workflow success; preserve checkpoints; ray-tracer and finished film are separate gates, not implied by solver success.
- Implemented: C++ standalone proof in experiments/pancakes/cpp-engine/honey_mpm.cpp (commit 03277c3), scope README (dfd8063), Actions CI `.github/workflows/pancake-cpp-engine.yml` (commit b7e7fc8).
- Local proof: g++ C++17 -O2 -Wall -Wextra -Wpedantic -Werror passed; 400 particles, 1600 substeps, 5 PPM frames, center of mass y 0.770 -> 0.48735, minimum y .45435, max speed 2.34. This is diagnostic 2D only, not physically calibrated 3D honey or photorealism.
- Next: verify GitHub Actions run and output contents, archive durable evidence, then extend with surface and renderer.

