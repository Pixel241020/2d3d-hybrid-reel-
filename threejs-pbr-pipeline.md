# Three.js True-3D + CC0 PBR Reel Pipeline

Battle-tested workflow for building **100% real 3D vertical `1080×1920` (9:16)** worlds behind hybrid 2D-on-3D billboard characters—with zero static background images, real camera dives/orbits, dynamic tracking shadows, real CC0 PBR textures, selective bloom, motion blur, and safe chunked headless MP4 rendering.

---

## 1. Local Setup (Fast & Self-Contained)

1. Install Three.js locally in your project/scratch folder:
   ```bash
   npm --prefix <scene_dir> install --no-save three
   ```
2. Fetch free **1K CC0 PBR texture sets** from Poly Haven (`color.jpg`, `normal.jpg`, `roughness.jpg`):
   ```bash
   python3 scripts/fetch_polyhaven_pbr.py <scene_dir>/textures \
     brick=red_brick asphalt=asphalt_02 concrete=concrete_floor_02 wood=wood_planks
   ```
3. Optional: Fetch **`Poppins-ExtraBold.ttf`** for exact `@latematchastudios`-style lower-third subtitles:
   ```bash
   curl -sSL -o <scene_dir>/Poppins-ExtraBold.ttf \
     "https://github.com/google/fonts/raw/main/ofl/poppins/Poppins-ExtraBold.ttf"
   ```

---

## 2. Scene Architecture & Post-Processing (`EffectComposer`)

Use a native ES module `<script type="importmap">` pointing `three` → `./node_modules/three/build/three.module.js` and `three/addons/` → `./node_modules/three/examples/jsm/`.

- **Renderer:** `antialias: true`, `preserveDrawingBuffer: true`, `setPixelRatio(1)`, `outputColorSpace = THREE.SRGBColorSpace`, `toneMapping = THREE.ACESFilmicToneMapping`, `toneMappingExposure = 0.96`, `PCFSoftShadowMap`.
- **Post-Processing Stack (in order):**
  1. `RenderPass(scene, camera)`
  2. `UnrealBloomPass(res, strength=0.11, radius=0.36, threshold=1.18)` — *keep threshold > 1.0 and strength low (`0.10–0.14`) so skies/bridges never wash out!*
  3. Custom `ShaderPass` combining:
     - **Edge-masked radial velocity blur** during high-speed dives/swings (center hero stays razor sharp)
     - **Warm/cool split-tone** (cool violet-indigo shadows, warm amber highs)
     - **Impact flash** uniform (brief subtle spike on `*THWIP!*` / strikes)
     - **Soft cinema vignette** (`0.32–0.38`) + **anti-banding film grain** (`0.020`)
  4. `OutputPass()`
- **Sky Dome Shader:** Custom `BackSide` sphere gradient (`uZenith`, `uMid`, `uHorizon`, `uGround`) with a controlled sun disk (avoid high HDR values > `1.0` unless paired with tuned bloom threshold).
- **Dynamic Tracking Shadow Frustum:** Parent/update `keyLight.target.position` to follow the hero character each frame with a tight `2048×2048` shadow camera (`±46` units) so real 3D silhouette shadows stay crisp on rooftops, bridges, and streets.

---

## 3. CC0 PBR Material Rules (Harmonized With 2D Characters)

1. **Color Space:** Set `THREE.SRGBColorSpace` **only** on `map` and `emissiveMap`. Leave `normalMap`, `roughnessMap`, and `bumpMap` in linear space.
2. **Anisotropic Filtering:** Always set `tex.anisotropy = renderer.capabilities.getMaxAnisotropy()` on roads, rooftops, buildings, and billboards so grazing-angle lines stay sharp to the horizon.
3. **Avoid Photoreal Clash:** Keep `normalScale` restrained (`0.25–0.65`) and bias `roughnessMap` matte (`0.75–0.96`) on brick, asphalt, and concrete—never create mirror-donut puddle glare under a low sunset sun.
4. **Window Compositing Trick (Buildings):**
   - Tile real `red_brick` (`color`, `roughness`, `normal`) onto an offscreen canvas (`512×1024`), multiply a gentle NYC hue tint, then paint window recesses, mullions, and sills on top.
   - Simultaneously paint a synchronized **glossy glass `roughnessMap`** (`#2e2e2e`–`#3a3a3a`), **flattened glass `normalMap`** (`rgb(128,128,255)`), and **selective amber `emissiveMap`** (`#ffcf80`, intensity `~0.72`) so only lit windows glow in `UnrealBloomPass`.
5. **Endless Horizon Closure:** Terminate avenues with a distant landmark (e.g., steel arch bridge + skyline silhouette ring) dissolved into `FogExp2`—never let a road end abruptly on empty ground.

---

## 4. Hero Billboard, Secondary 3D Motion & Deterministic Clock

- Expose **`window.renderFrame = function(t)`** deriving **every** transform deterministically from `t` (use a seeded PRNG like Mulberry32—never `Math.random()` or `Date.now()`).
- Draw the **2D chibi hero** to a live offscreen `<canvas>` texture on a `MeshStandardMaterial` plane (`alphaTest: 0.25`, `castShadow: true`, moderate `emissiveIntensity: 0.28–0.34`), rotated to face the camera (`quaternion.copy(camera.quaternion)` + `rotateZ(spRotZ)`).
- Add a subtle radial **additive halo plane** behind the hero when backlit against the sun.
- Pair dynamic **3D assets**: animated multi-lane vehicles with contact AO + faint additive headlight cones (`opacity ≈ 0.075`), bird-shaped 3D pigeons (swept curved wings + tail fan + beak), alpha-masked tapered feathers, rooftop dust puffs, subtle thin wind speed streaks (`opacity ≈ 0.18`), multi-cluster trees in planter curbs, fire escapes, shop awnings, traffic signals, blinking rooftop beacons, and diegetic billboards.
- Use **multi-segment elastic 3D rope cylinders** for webs/cables pinned directly to actual building corner coordinates (with a crisp splat sphere & expanding shockwave ring on attach).

---

## 5. Safe Chunked Headless MP4 Rendering (SwiftShader)

Software WebGL (`SwiftShader`) with `EffectComposer` + `2048×2048` shadows + PBR textures takes ~`2.0–2.6s` per `1080×1920` frame. To avoid remote 10-minute command timeouts:

1. **Always run `--stills-only` first** (5 key frames, ~15s) and inspect with `view_file` for glare blowout, puddle reflections, framing, web-to-glove alignment, and subtitle safety before launching the full render.
2. **Render in safe chunks** of `~108–150` frames (`--start-frame` / `--end-frame`), saving `frames/frame_0000.jpg` (skip existing files so interrupted runs resume instantly).
3. **Zero-overhead temporal motion blur in `--encode-only`:** During fast action windows (dives, swings, slams), blend `im_curr` with the already-rendered previous frame `prev_raw` (`Image.blend(im_curr, prev_raw, 0.28)`)—zero extra WebGL render cost!
4. **Audio & Subtitles:**
   - Mix stereo `44.1 kHz` SFX (footsteps, sub-bass launch drop, canyon slapback echo on snaps/impacts, Doppler horns, fluttering birds, harmonic chord swells) normalized toward **`-14.5 dBFS` RMS** / soft-limited.
   - Overlay **`Poppins-ExtraBold`** subtitles (`1–2` words per beat, `#FFFFFF` fill + thick `#000000` stroke + soft shadow at `y ≈ 1525 px`).
   - Encode H.264 (`libx264`, `yuv420p`, `crf=19`, `+faststart`) + AAC (`192 kbps`).
