---
name: motion-presentation
description: Cinematic HTML training decks using persistent Three.js scenes and editorial composition.
---
# Motion presentation
Reference workflows: https://github.com/asashades/asa-slides ; https://github.com/Flaeren/immersive-3d-web ; https://github.com/zarazhangrui/frontend-slides . This is a local adaptation, not a verbatim upstream installation.
Preserve source content and notes. Storyboard each slide with a visual purpose, camera, staging, entry, action, exit and duration. Use fixed 1920x1080 stage, uniform fit, no scrolling. Alternate editorial compositions: full-bleed hero, macro detail, typographic interlude, wide scene, split sequence. Avoid repeated text-left/model-right. Use persistent GLB actors, realistic relative scale, ground contact, shadows, and intentional camera framing. Animate meaningful model parts and transitions, not constant spin. Autoplay with pause and navigation. Use GSAP timelines or equivalent deterministic keyframes. Bundle dependencies via Vite. Verify every slide screenshot and sample transition video in desktop and phone aspect ratios. Reject overlaps, cropped titles, floating actors, unreadable text and repetitive compositions even if runtime tests pass. Keep private slide content out of public repository.
