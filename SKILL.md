---
name: hybrid-2d3d-reel-animation
description: >-
  Unified end-to-end pipeline for creating vertical 9:16 hybrid 2D-on-3D
  animated Reels (reverse-engineered from @latematchastudios and upgraded with
  true-3D Three.js + Poly Haven CC0 PBR textures, selective bloom, motion blur,
  cohesive 2.5D blending, fixed-timestep physics, Poppins subtitles, and
  mandatory visual QA). Use this skill whenever the user asks to design,
  prompt, build, render, or critique hybrid 2D-on-3D Reels, 3D city/environment
  scenes, PBR textures, character rigs, impact physics, Blender scenes, or
  burned-in subtitles.
---

# Hybrid 2D-on-3D Reel Animation (Unified v4: True 3D + CC0 PBR)

A complete, one-shot production pipeline for **2D-on-3D animated Reels** at `1080×1920` (9:16). Everything below—**true 3D WebGL worlds with CC0 PBR textures** (or fast stylized 2.5D diorama plates when camera stays nearly locked), **seamless 2.5D blending**, **real physics & impact frames**, **motion blur**, **synthesized SFX**, **`Poppins ExtraBold` 1–2 word subtitles**, and **visual QA**—applies **by default**.

- **True-3D Three.js + CC0 PBR + Post-FX + Chunked Render (Default for moving 3D cameras/action):** [references/threejs-pbr-pipeline.md](./references/threejs-pbr-pipeline.md)
- **Exact palettes, geometry ratios, blending specs & physics constants:** [references/visual-style-bible.md](./references/visual-style-bible.md)
- **Blender + FFmpeg export checklist:** [references/blender-pipeline-checklist.md](./references/blender-pipeline-checklist.md)
- **Poly Haven CC0 1K/2K PBR texture downloader:** [scripts/fetch_polyhaven_pbr.py](./scripts/fetch_polyhaven_pbr.py)
- **Reusable Python 2.5D lighting + physics module:** [scripts/physics_25d_core.py](./scripts/physics_25d_core.py)
- **Default Cast & Expression Pose Loader (cutout + 2.5D blending + grounding):** [scripts/character_library.py](./scripts/character_library.py)
- **True 3D Articulated Character Rigs (real bones + 9 animation clips):** [scripts/lowpoly_rig_3d.js](./scripts/lowpoly_rig_3d.js)
- **Approved Rigged-3D Production Presets (bloom, lighting, camera, chunking, audio, clean-shaven Dad):** [references/rigged-3d-production-presets.md](./references/rigged-3d-production-presets.md)
- **Saved Low-Poly Cast & 36-Pose Expression Library (6/6 characters complete):** [references/character-pack.md](./references/character-pack.md) (`assets/characters/` + `assets/expressions/`)
- **Styled ASS subtitle generator:** [scripts/generate_subtitles_ass.py](./scripts/generate_subtitles_ass.py)

## 0. Default Cast & Dual Rigging Workflow (Always Use First!)

Whenever a user asks to make a Reel/video with *"my characters"*, a story cast, colony/family/everyday scenes, or doesn't specify a different hero design, **default directly to the 6 saved chunky low-poly faceted characters**:
- `indian_man_white_shirt`, `indian_woman_kurta`, `indian_boy_kid`, `indian_uncle_glasses`, `indian_grandmother_saree`, `city_officer_guard`.
- **For True 3D Scenes & Camera Orbits (`scripts/lowpoly_rig_3d.js`):** Use `buildCharacterRig(id, THREE)` + `animateRig(rig, clip, t, phase)` for **real 3D articulated bone rigs** (`idle`, `walk`, `run`, `wave`, `laugh`, `drink_chai`, `splash_jump`, `scold`, `salute`), periodic blinking, dynamic 3D cast shadows, held chai-cup prop socket, and full 360° camera freedom.
- **For Quick 2D Expression Close-Up Inserts & 2.5D Dioramas (`scripts/character_library.py`):** Use `load_turnaround_sprite` (`front`, `side`, `side_left`, `back`, `seated`) and `load_expression_sprite` (`wave`, `laugh`, `shock`, `angry`, `think`, `run`) to preserve the exact illustrated 2D facial expressions with white/silver-safe floodfill cutout, lighting blend, and grounded contact AO.
- Pair this cast with **matching chunky matte low-poly stylized 3D worlds** (instanced clay roof tiles, turned balusters, multi-petal flowers, clearcoat puddles, PMREM sky reflections) so characters and environments share one cohesive studio look.

## 1. Choosing the 3D World Pipeline

- **Default — True 3D Three.js + CC0 PBR** ([references/threejs-pbr-pipeline.md](./references/threejs-pbr-pipeline.md)): Use whenever the Reel needs real 3D camera dives, orbits, chasing swings, moving 3D traffic/crowds, dynamic tracking shadows, or endless horizon depth.
  - Fetch seamless **1K CC0 PBR sets** (`color.jpg`, `normal.jpg`, `roughness.jpg`) via `scripts/fetch_polyhaven_pbr.py`.
  - Composite crisp architectural details & **selective warm `emissiveMap`s** directly onto real brick/asphalt/concrete textures with max anisotropy, restrained `normalScale` (`0.25–0.65`), and matte-biased roughness so real PBR never clashes with the 2D chibi hero.
  - Run **`EffectComposer`**: `RenderPass` → subtle `UnrealBloomPass` (`strength ≈ 0.11`, `threshold ≈ 1.18`) → `ShaderPass` (edge-masked radial speed blur, split-tone, vignette, anti-banding film grain) → `OutputPass`.
  - Render via Playwright + SwiftShader using **`--stills-only` look-dev QA first**, then **safe chunks of `108–150` frames** (`--start-frame`/`--end-frame`) so jobs stay under remote 10-minute limits, and stitch with **zero-overhead temporal motion blur** in `--encode-only`.
- **Fast Alternative — Stylized 2.5D Diorama Plates:** For intimate locked/dolly shots (no orbits or canyon dives), generate chunky, rounded, smooth matte stylized 3D diorama plates (`generate_image`)—zero gritty photoreal noise, zero people/text—and drive via `physics_25d_core.py`.

## 2. Default 2.5D Blending Stack (Always Apply Together)

1. **Harmonized character ink & palette**: Use deep plum-charcoal ink (`#221D26`, not harsh `#000`), slightly cream face (`#F2EEE6`), and warm matte garment colors (never neon). Add subtle `0.42 px` anti-alias feathering after lighting.
2. **Ambient tint + feathered light-wrap**: Multiply sprites gently by scene ambient RGB, sweep a smooth horizontal **warm/cool light-wrap gradient** across the key-lit side, and add a soft blurred rim-bloom along the light-facing silhouette edge.
3. **Grounded shadows & boot AO**: Always pair a **tight soft dark contact AO ellipse** right under both boots with a **longer feathered directional cast shadow** pointing away from the key light (and optional subtle dirt/mud fade on boot soles). When a character jumps/hops, shrink & soften the contact AO proportionally to lift height.
4. **Low Z-sandwiched foreground mist**: Drift a subtle, low-opacity (`alpha 10–24`, `y` grazing boot toes—never washing out legs/knees!) fog strip *in front of* the ground contact plane.
5. **Foreground parallax silhouettes**: Frame bottom corners with softly blurred dark foliage moving slightly faster than the midground during camera dollies.
6. **Unified atmospheric wash**: Tint the final composite with a light `4–8%` full-frame atmosphere wash so 3D diorama and 2D sprites share one contrast curve.

## 3. Real Physics & Impact System (No Floaty Linear Motion!)

Import [scripts/physics_25d_core.py](./scripts/physics_25d_core.py) for Python/Pillow renders (or mirror the same curves in Blender/After Effects):

1. **Fixed-timestep substeps (`4×` per frame)** so springs and particles stay rock-solid at 24/30 fps.
2. **Mass-spring-damper camera rig (`Spring1D`)**: Drive camera `(x, y, zoom_kick, roll)` via velocity impulses synced **dead-on** to thunder cracks, impacts, and comic/dramatic hits—never plain `sin(frame)` wobble.
3. **Weighty character kinematics**:
   - **Anticipation coil** (pull back + vertical stretch `sx=0.94, sy=1.06`)
   - **Snappy gravity-accelerated slam** (quadratic curve + kinetic motion-smear crescent behind tool/limb)
   - **2–3 frame Hit-Stop freeze** (`0.075–0.12s`) + volume-preserving **squash-and-stretch** (`sx=1.15, sy=0.85`)
   - **Secondary spring follow-through** (head-lag angle + coat-hem sway + subtle breathing bob in idle shots)
   - **Recoil hops** on big impacts use real gravity (`2250 px/s²`) + **landing squash** on touchdown.
4. **Live-tip ballistic particles & collisions**: Spawn faceted rotating debris/clay chunks, water droplets, and velocity-stretched sparks directly from the **actual rotated tool/prop tip**. Simulate gravity, air drag, angular spin, ground restitution bounce, friction, dust puffs, and expanding perspective puddle/shockwave rings.
5. **Secondary prop physics**: Pendulum ODE on hanging lanterns/signs (wind + shock impulse) and spring-damped overshoot/settle on reveal cards/Polaroids (never plain cubic ease).

## 4. Format, Audio & Subtitle Defaults

- **Master canvas**: `1080×1920` (9:16), `24 fps` (cinematic impact punch) or `30 fps`, H.264 `yuv420p` + stereo `44.1 kHz` AAC.
- **Audio-locked beats**: Synthesize or align rain/wind ambience, thunder/whoosh, impact thuds, metallic clinks/latches, and mood music swells to the **exact** timestamps firing physics impulses.
- **Subtitles**: 1–2 short words per beat, bold geometric sans-serif, `#FFFFFF` fill + thick `#000000` stroke + soft drop shadow, centered cleanly at **`y ≈ 77–78%` height** (`~1495–1505 px` on `1920 px`) so boots/action never collide with captions or Instagram's bottom UI. Place optional uppercase opening title cards in open upper sky space (`y ≈ 22–25%`), never over the hero or focal gate.
- Run [scripts/generate_subtitles_ass.py](./scripts/generate_subtitles_ass.py) to emit reusable `.ass` captions alongside the burned-in MP4.

## 5. Mandatory Visual QA & Delivery Gate

Before finishing **every** video render:
1. Save a **5-shot storyboard contact sheet** (`1` frame per shot) **plus** a **consecutive impact-frame strip** (anticipation → smear → hit-stop squash → ballistic arc → climax impact).
2. Inspect both images with `view_file` and verify:
   - Stylized 3D background and 2D character share cohesive softness/lighting (zero sticker clash).
   - Boots sit solidly planted with visible contact AO; low mist never washes out legs.
   - No clipped/bleeding inner photo frames, hairlines covering eyes, title cards overlapping characters, or subtitles covering boots.
   - Impact strip visibly shows anticipation stretch, squash, shock ring, and live-tip debris/sparks.
3. Fix any defect and re-render before returning links; mark every task checklist step `done` before the final reply.
