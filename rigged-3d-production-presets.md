# Approved True-3D Rigged Production Presets (`rain_garden_rigged_reel.mp4`)

Locked defaults approved after iterative visual QA on the **Monsoon Chai / Rainy Garden** true-3D rigged Reel (`1080×1920`, 9:16, `12.0s`, `24 fps`, H.264 `crf 18`, AAC `160k`). Apply these exact settings by default on future true-3D rigged Reels.

## 1. Workflow Gate (Always Preview First!)
1. Build the **true 3D world** (never substitute static 2D images when 3D camera motion or textures are requested).
2. Capture **3 camera-angle stills** (`wide`, `veranda`/mid-closeup, `lawn`/hero-low) at `1080×1920` and show the side-by-side preview sheet **first**.
3. Wait for user approval (or tweaks) **before** running the chunked full-video render.

## 2. Renderer, Tone Mapping & Post-FX (`EffectComposer`)
- **Canvas:** `1080×1920` (9:16), `antialias: true`, `preserveDrawingBuffer: true`, `setPixelRatio(1)`.
- **Color & Shadows:** `ACESFilmicToneMapping`, `toneMappingExposure = 1.04`, `SRGBColorSpace`, `PCFShadowMap` (`2048×2048` key directional shadow map, `bias = -0.0005`, `radius = 2.6`).
  - Note: Avoid deprecated `PCFSoftShadowMap` in current Three.js (`THREE.WebGLShadowMap` falls back to `PCFShadowMap`).
- **Environment Reflections:** Procedural `PMREMGenerator` sky-dome + warm lantern hotspot so puddles, brass, wet roof tiles, and porcelain cups reflect cohesive sky/warm colors.
- **Post-Processing Chain:**
  1. `RenderPass(scene, camera)`
  2. `UnrealBloomPass(new Vector2(W, H), 0.08, 0.40, 1.15)` *(restrained to prevent white specular puddle glare!)*
  3. Custom `ShaderPass`: subtle vignette (`dot(p, p) * 0.34`) + gentle teal-shadow (`0.95, 1.00, 1.04`) / warm-highlight (`1.03, 1.01, 0.96`) split-tone.
  4. `OutputPass()`

## 3. High-Detail Low-Poly 3D World & Materials
- **Cached CC0 1K PBR Texture Sets:** Reuse `concrete`, `wood`, `brick`, and `asphalt` (`color.jpg`, `normal.jpg`, `roughness.jpg`, `anisotropy = 8`, restrained `normalScale = 0.20–0.46`).
- **Architectural Detail (no plain boxes):**
  - Curved ribbed **Mangalore clay roof tiles** via `InstancedMesh` (`24×10 = 240` half-cylinder tiles) over wooden deck & rafters, `clearcoat: 0.38`.
  - **Open-span veranda** (outer pillars only—no center pillar blocking tea-table/character close-ups!).
  - Turned `LatheGeometry` veranda balusters, sculpted stepped pillars + corbel brackets, paneled wooden door w/ brass knob, mullion window w/ warm interior glow.
- **Hero Props:**
  - `LatheGeometry` + `TubeGeometry` brass chai kettle (`metalness: 0.90`, `roughness: 0.20`), ceramic cups/saucers (`clearcoat: 0.85`), rising 3D translucent steam puffs, brass *urli* bowl w/ floating petals.
- **Botanical Garden:**
  - Curved `TubeGeometry` branching trees + multi-layer `IcosahedronGeometry` canopy clusters.
  - Multi-petal 3D blooming flowers (6 angled petals + golden stamen center + leaf base).
  - `InstancedMesh` grass blades **filtered outside puddle ellipses** (`dx² + dz² < 1.05`).
  - Puddles: `MeshPhysicalMaterial` (`roughness: 0.04`, `metalness: 0.14`, `clearcoat: 1.0`, `clearcoatRoughness: 0.03`, `reflectivity: 0.98`, `opacity: 0.82`).

## 4. Cast & Rigging Defaults
- **True 3D Rig Module:** [`scripts/lowpoly_rig_3d.js`](../scripts/lowpoly_rig_3d.js)
  - All 6 characters: `indian_man_white_shirt` (**clean-shaven**, protruding 3D beard removed per user preference), `indian_woman_kurta`, `indian_boy_kid`, `indian_uncle_glasses`, `indian_grandmother_saree`, `city_officer_guard`.
  - Default scale multiplier inside diorama worlds: `1.46–1.56×`.
  - Clips: `idle`, `walk`, `run`, `wave`, `laugh`, `drink_chai`, `splash_jump`, `scold`, `salute`.
  - Real 3D lighting & cast shadows enabled on every bone mesh.
- **2D Expression Inserts:** Keep [`scripts/character_library.py`](../scripts/character_library.py) + `assets/expressions/` (6/6 sheets, 36 poses) available whenever quick illustrated 2D close-ups are wanted.

## 5. Lighting & Atmosphere (Monsoon / Cozy Warm-vs-Cool Preset)
- `HemisphereLight(0xd9eef5, 0x62824c, 1.18)`
- `DirectionalLight(0xe4f3f9, 1.38)` at `(14, 21, 11)` (`2048×2048` shadow map)
- Back Rim `DirectionalLight(0xb2d8ea, 0.55)` at `(-12, 10, -14)`
- Practical Amber Lantern `PointLight(0xffb452, 21 ± flicker, 14.5, 1.35)` + soft additive glow sprite + warm porch bounce `PointLight(0xffd29a, 8.5, 10.5, 1.6)`
- `FogExp2(0x95b2bc, 0.022)` + 420 falling depth-space 3D rain line segments + expanding puddle ripple rings.

## 6. Camera Choreography & Chunked Rendering
- **Smooth `smoothstep` 3-shot camera moves** (avoid harsh cuts; keep extra side margin on close-ups and verify background characters aren't hidden behind foreground jumping kids):
  - Shot 1 (`0–4s`): High 3/4 establishing push-in orbit (`fov 45→42`).
  - Shot 2 (`4–8s`): Veranda dolly-in (`pos z: 6.95→5.95`, `fov 46→43`).
  - Shot 3 (`8–12s`): Low garden sweeping arc (`pos x: 6.4→4.1`, `y: 2.25→2.65`, `z: 9.6→8.8`, `fov 46→44`).
- **SwiftShader Render Chunking:** Under ~3.6–4.0s/frame at `1080×1920`, render in safe chunks of **`96` frames** (`~6 min/chunk`, e.g., `0..96`, `96..192`, `192..288`), skipping already-rendered frames so runs are resumable.
- **Encode & Motion Blur (`--encode-only`):** Zero-overhead temporal blend (`12%` previous frame except on shot boundaries), `libx264 -preset medium -crf 18 -pix_fmt yuv420p`, stereo AAC `160k @ 44.1 kHz`, `-movflags +faststart`.

## 7. Audio & Subtitle Defaults
- **Audio (`44.1 kHz` stereo WAV):** Low-pass filtered monsoon rain patter + subtle high drop tickles + warm F-major pad + gentle plucked melody (`0.75s` note spacing) + splash taps synced to jump cycle (`sin((t+0.15)*5.8)`).
- **Typography (`Poppins-ExtraBold.ttf`):**
  - Upper-sky opening title card (`y ≈ 240 px`, `78 px` + subtitle tag `y ≈ 336 px`, `30 px`) on Shot 1 only.
  - Bottom beat captions at `y = 1620 px` (`76 px`, `stroke_width = 8`, `#FFFFFF`/warm tint fill, dark `#181C20` outline + drop shadow).
  - Always emit reusable `.ass` captions alongside the MP4.
