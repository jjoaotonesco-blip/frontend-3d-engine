---
name: frontend-3d-engine
description: Create and validate 3D assets for professional presentations using remote Blender.
---
# Provisional production skill
This is a new Blender workflow, not a recovered copy of frontend-slides-3d v0.3. Import the original template separately before claiming compatibility.
1. Define reference, intended slide composition and object dimensions.
2. Build named components with bevels, physically based materials and consistent scale.
3. Export GLB before adding studio lighting and backdrop.
4. Render four views with CPU Cycles; inspect each visually.
5. Revise geometry and materials based on observed defects; repeat at least three review passes for complex assets.
6. Validate GLB and preserve .blend and source. Integrate with Three.js only after approval.
7. Keep text editable in PPTX; use static render fallback for unsupported web animation.

## Autonomous execution contract
When asked to produce assets or a presentation, execute the task rather than merely describing a plan. Treat all requested deliverables as one production session.
- Read the source presentation and inventory every slide and required asset before building.
- Maintain a production checklist with pending, built, rendered, inspected, revised and accepted states.
- Continue directly to the next actionable step after every tool result. Do not end a turn simply because a commit was created, a workflow was triggered, or one asset finished.
- Batch independent assets and run jobs in parallel where supported. Inspect actual job status, logs and artifacts; repair failures and rerun. Preserve successful outputs when another asset fails.
- Use available execution time for substantive work. While rendering is underway, prepare other assets, animation hierarchies, slide layouts and validation scripts. Avoid empty polling loops.
- Do not ask for routine approvals or require the user to say continue. Ask only when an essential decision cannot reasonably be inferred or an action requires explicit authorization.
- For each complex asset, inspect front, side, rear and three-quarter renders, record defects, revise and rerender for at least three review passes. A script or successful CI job alone is not visual approval.
- Build realistic, proportionate, materially differentiated assets with functional pivots, correct parent-child transforms, and task-specific animation. Avoid generic spinning models and decorative repetition.
- For presentation delivery, integrate accepted assets into meaningful slide compositions and interactions, preserve editable text, render all slides, check layout and factual fidelity, and test the actual deliverable format. Distinguish native PPTX capabilities from HTML-only effects.
- End the session with a verified deliverable whenever feasible. If a genuine tool, permission, time or execution limit prevents completion, report exact completed artifacts, unresolved failures and the next executable step. Never claim background work or completed validation without evidence.
- Keep progress reports concise and evidence-based; prioritize tool execution over repeated promises.

## HTML presentation production
Inventory source slides and notes privately; map each slide to a layout, asset and meaningful interaction. Use Broadside editorial composition: transparent canvas, no viewer frames, large typography, consistent lighting and restrained industrial colors. Do not claim original template compatibility without importing it. Use npm-pinned Three.js and Vite; no runtime CDN. Use named GLB nodes, meaningful pivots, camera transitions and explicit controls; no decorative spinning. Render only the active scene, reuse assets, cap pixel ratio and release GPU resources. Provide accessible keyboard navigation and static fallback. Build with CI when local tools fail. Test every slide, navigation and every declared interaction with Playwright, collect console/WebGL errors and screenshots, inspect screenshots and revise. Package dist with all dependencies. Keep private presentations local or in authorized private storage. A passing build alone is not completion.

## Browser and publication gate
Run Chromium/Playwright on GitHub Actions with SwiftShader and verify WebGL pixel readback, desktop/mobile screenshots and video. Inspect evidence before release. Publish tested public demos to Vercel only when the intended project and protected CI credentials are configured. Private presentation content must not enter this public repository; use authorized private deployment instead. Deliver a verified direct presentation URL, not a file picker, when publication is authorized. Never claim a queued deployment or a passing fixture validates a different presentation.

## Presentation design
Follow skills/motion-presentation/SKILL.md for all HTML 3D decks.
