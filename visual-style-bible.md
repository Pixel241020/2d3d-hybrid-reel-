# Visual Style Bible — Hybrid 2D-on-3D Reel Pipeline

Minute visual specifications distilled from frame-level analysis of **10 Reels** by `@latematchastudios` (`Late Matcha Studios`, Dec 8–21, 2026). All pixel sizes are scaled to a standard **`1080×1920` (9:16)** master canvas (observed web player render was `337×599.11 px`, exact 9:16).

---

## 1. Character Design Sheet Geometry

| Feature | Proportion / Spec (`1080×1920` master reference) | Notes |
| :--- | :--- | :--- |
| **Head** | `40%–50%` of total character height | Slightly squashed horizontal oval or crisp circle; stark flat white (`#F7F7F5`) or warm light peach/tan (`#F3D6BE`). |
| **Torso** | `35%–40%` of total height | Simple rounded pill, trapezoid, tunic, or shirt block. Flat fill + optional subtle halftone dots, stripes, plaid, or pocket/pen details. |
| **Limbs (arms/legs)** | `6–10 px` uniform stroke width (at medium shot) | Stick/noodle limbs in solid black or dark charcoal/brown (`#1C1414` / `#2A1A1A`). Simple rounded-mitten hands (no articulated fingers unless holding a prop). |
| **Feet / shoes** | Tiny dark horizontal ovals | Minimalist; planted firmly on ground contact shadow plane. |
| **Outer ink contour** | `6–10 px` uniform (head/torso/hat/props); `~3–5 px` on interior details | Dark espresso-black (`#1A1616` to `#111111`) — slightly softer than pure `#000` on warm scenes. |
| **Eyes** | Oversized, high contrast | 4 core states: (a) big white sclera ovals + black pupil dots (curious/neutral), (b) upward arcs `^ ^` (heartwarming/happy), (c) tight angled `><` arcs (effort/strain), (d) narrow half-lid horizontal ovals (deadpan/suspicious). |
| **Eyebrows** | Thick, detached floating strokes | Hover above eyes/hat brim to exaggerate emotion instantly at mobile thumbnail scale. |
| **Mouth** | Bold flat shapes | Small calm dash (neutral), wide D-shape grin or scream with solid white top-teeth bar (action/urgency), small rounded "o" (surprise). |
| **Signature accessories** | Instantly signal role/setting | Flat cap, heavy handlebar mustache + glasses + pocket pens (Indian dad/uncle), flying helmet + round goggles (pilot), yellow hard hat + orange hi-vis vest (engineer), woven turban/cap + numbered bib (`#7`, `#3`), peaked officer cap (`押` badge or uniform star). |

---

## 2. Mood & Color Palette Archetypes

Pick one palette per scene (often contrast **2 palettes** within a single Reel for emotional arc — e.g., *Cozy Rainy Memory* → *Idyllic Pastoral Meadow*).

### A. Idyllic Pastoral Meadow *(Heartwarming / True Story — `1.1M` benchmark)*
- **Sky & horizon**: Crisp cerulean-to-soft-cyan gradient (`#6FA8DC` → `#CFE2F3`), fluffy rounded white cumulus clouds, atmospheric haze on far hills.
- **Ground**: Vibrant warm meadow green (`#6DA34D` to `#8DC26F`) with scattered tiny wildflowers and winding dirt/gravel track.
- **Key light**: High midday-to-afternoon sun (`#FFF3D1`, slight warm rim), crisp grass contact shadows.
- **Mood props**: Sheep, wooden fence, distant tree clusters forming a geometric reveal from overhead camera angle.

### B. Cozy Rainy Memory *(Emotional Setup / Nostalgia)*
- **Environment**: Warm candlelit/interior dark wood tabletop (`#4B3426`), framed vintage photo (e.g., `"1995"`), wet glass windowpane with streaked rain droplets and cool slate blue-grey outside (`#4B5B6E`).
- **Accent light**: Soft golden bokeh / tungsten lamp glow (`#F5B95B`).
- **Camera feel**: Intimate close-up with shallow DOF blurring rain behind foreground frame.

### C. Sunset War / Action Drama *(History / Patriotic / Tension)*
- **Sky**: Warm apricot-gold horizon fading into dusty lavender-plum clouds (`#F6AE6B` → `#B87878` → `#5E5673`).
- **Vehicles/Structures**: Riveted olive-drab metal (`#565B3A` with warm sunset specular highlights), weathered rusted-steel truss bridge (`#4A3E3B`).
- **Water**: Dark violet-blue river ripples catching bright gold/peach sky reflections.
- **VFX**: Billowing dark smoke + glowing amber fire plumes (`#FF7A18`), helicopter rotor-blur discs, tiny bird silhouettes in upper sky.

### D. Golden-Hour Domestic Interior *(Indian Family Comedy / Tech Explainer)*
- **Walls & cabinets**: Soft cream plaster paired with teal/mint kitchen cabinets (`#3B8B8C`) and coral/terracotta curtains (`#D96B52`).
- **Cultural dressing**: Marigold-and-mango-leaf *toran* garland across ceiling beams, patterned ceramic floor tiles, everyday stainless/plastic props (white bin, cups, smartphone + tablet).
- **Key light**: Strong diagonal golden-hour sunbeams slicing through windows (`#FFD58A`) onto the tiled floor with sharp mullions.

### E. Cool Institutional / Veterinary Interior *(Animal / Human-Interest Story)*
- **Surfaces**: Cool desaturated ceramic wall/floor tiles (`#BFD0D6` / `#9FB1B8`) with high specular roughness reflections.
- **Dual-temperature lighting**: Cool overhead fluorescent tube (`#E3F2FD`) contrasted against one warm yellow spherical wall lamp (`#FFD166`) and twilight blue window showing bare trees.
- **Hero focal contrast**: Bright saturated hero prop (e.g., plush orange orangutan toy) pops unmistakably against cool blue-grey tiles.

### F. Stylized Daylight Exterior / Aerial *(Geography / Engineering / Comedy)*
- **Sky**: Saturated clear blue (`#4DA6E8`) with bright white puffy clouds.
- **Props**: Painted wooden boat, orange hi-vis vest, bright blue steel truss bridge, concrete piers, border checkpost signage, pebble/leaf ground scatter.
- **For pure 3D aerial towns**: Warm terracotta/pastel roofs (`#E8BE7A`, `#E8C5C5`, `#B7D59B`), dark slate single road cutting dead center up the ridge, deep blue-green mountain valley haze.

### G. Deep Space / Cosmic *(Science / Astronomical Event — `185.4K` benchmark)*
- **Backdrop**: Pure deep navy-black starfield (`#03050B`) with sparse varied-size starlight pinpoints.
- **Hero bodies**: Glowing golden-amber Sun (`#FFAE2B` with solar prominence loops and lens bloom), dark rocky asteroid with jagged **emissive molten magma cracks** (`#FF6B1A` / `#FFD166`), glowing dust/debris trail streaming behind.

### H. Mall / Public Atrium *(Trending Challenge / News)*
- **Surfaces**: Glossy reflective cream marble tiles, multi-story glass railings, overhead recessed warm white spotlights.
- **Focal staging**: Saturated red carpet (`#A92626`) with crisp painted white contestant boxes (`#F5F5F5`), metallic silver SUV grille/headlight framing the side.

---

## 3. Camera Language & Shot Grammar

| Shot Type | Framing | Typical Motion | Purpose |
| :--- | :--- | :--- | :--- |
| **Establishing Aerial** | Wide elevated view (town ridge, train platform w/ Mt. Fuji, 6-helicopter river formation) | Slow smooth forward dolly push-in or slight downward crane tilt | Sets scale & stakes in the first 1–3 seconds. |
| **Medium Two-Shot / Hero Billboard** | Waist-to-full-body 2D character inside lit 3D room/street | Gentle horizontal parallax drift or slow zoom-in (`1.0× → 1.08×`) | Carries narration/joke while letting 3D shadows & props shine. |
| **Tight Emotional Close-Up** | Head/shoulders filling 45–60% of frame height (e.g., pilot screaming in cockpit, train-door squeeze, framed `"1995"` photo) | Micro-handheld drift or subtle push-in; shallow DOF background | Peaks empathy, urgency, or comedic pain. |
| **Cosmic Orbital Reveal** | Wide sun → macro cracked asteroid → pull-back debris stream | Continuous sweeping 3D arc / exponential zoom | Turns abstract science facts into visceral scale. |

- **Transition style**: Clean hard cuts synced to spoken emphasis/clause breaks; reserve occasional smooth camera match-cuts or skyward pull-backs for the final reveal (e.g., heart-shaped forest only visible from the sky).

---

## 4. Subtitle & Title Card Exact Specification (`1080×1920`)

- **Font family**: Geometric rounded/heavy sans-serif (`Montserrat ExtraBold`, `Poppins ExtraBold`, or `Inter ExtraBold`).
- **Fill color**: Pure white (`#FFFFFF`).
- **Stroke / outline**: Solid black (`#000000`), **`7–9 px`** outside stroke (at `1080×1920`; visually ~2.5 px at `337 px` preview).
- **Drop shadow**: Soft dark (`rgba(0,0,0,0.65)`), `0 px` X, `4–6 px` Y, slight blur (`2–4 px`).
- **Alignment & placement**: Horizontally centered; vertical baseline at **`70%–75%` from top** (`MarginV ≈ 490–560 px` from bottom edge in `1080×1920` ASS coords) — safely above Instagram's bottom username/caption bar and mute icon.
- **Chunking rhythm**: **1–2 short words per beat** (rarely 3 short particles), lowercase or sentence-case matching spoken flow (examples: `"Is kisaan"`, `"ne 6,000"`, `"112 acres"`, `"wo toot"`, `"Dushman ne"`, `"helicopters"`, `"Ek zamane"`, `"Arre"`, `"tez ki"`, `"tha apni"`).
- **Optional Title Card**: Large uppercase white sans-serif (`LÜCHUN`, ~110–130 px, bold geometric, subtle glow or thin shadow) placed slightly above lower-third (`~56–60%` height) on opening aerial establishing shots.
- **Pause handling**: Hide subtitles cleanly during silent dramatic pauses or visual reveals so frames breathe.

---

## 5. Diegetic Branding & Anti-Reupload Hygiene

- Hide studio name subtly on **in-world 3D textures** (e.g., distant mall banner reading `LATEMATCH...`, train station signboard, painted side of a crate/boat) rather than overlaying a semi-transparent logo across the subject.
- Optionally pair with a clean copyright notice in the post caption when content begins trending.

---

## 6. 2.5D Blending & Stylized Diorama Integration Spec (v3 Default)

- **Plate style prompt keywords**: *minimalist stylized 3D animated diorama, chunky rounded forms, smooth matte painted shading, clay-like earth, simplified foliage blobs, mild shallow depth of field, NO photoreal grit or micro-noise, NO people/text.*
- **2D character color harmony**:
  - Outer ink: deep plum-charcoal `#221D26` (never harsh `#000000`).
  - Face plane: warm cream `#F2EEE6` (absorbs storm blue & amber lamp glow cleanly).
  - Garments: warm matte fills (e.g., mustard `#E0B648`, shade `#B0862E`) rather than neon primaries.
  - Final edge feather: `0.42 px` Gaussian blur after lighting composite.
- **Lighting integration**:
  - Multiply character softly by scene ambient RGB (e.g., storm `(0.86, 0.88, 0.96)`).
  - Horizontal key-light wrap gradient (`u^1.6`, `0.42–0.52` strength) + blurred silhouette rim bloom on the lamp-facing side.
- **Grounding & depth sandwich**:
  - Boot contact AO ellipse: `alpha 185–195` (scales/fades proportionally if airborne during a recoil hop).
  - Directional cast shadow: `shear_x ≈ ±1.0`, `scale_y ≈ 0.22`, `opacity 0.44–0.48`, blur `9 px`.
  - Subtle ground-stain fade on bottom `~17%` of boots (`alpha ≤ 120`).
  - Foreground ground mist strip: `alpha 10–24`, placed strictly **grazing boot toes** (never washing out knees/torso).
  - Foreground parallax corner bushes: dark desaturated silhouette (`blur 14 px`) moving faster than midground plane.
  - Unified atmospheric wash: `4–8%` tint across the entire final composite.

---

## 7. Real Physics, Weight & Impact Constants (`scripts/physics_25d_core.py`)

| System | Default Tested Parameters | Visual Purpose |
| :--- | :--- | :--- |
| **Fixed substeps** | `4` substeps per `24 fps` frame (`dt = 1/96 s`) | Rock-solid spring stability & crisp particle collisions |
| **Camera rig (`Spring1D`)** | `cam_x/y`: `k=260, c=18` · `zoom`: `k=180, c=14` · `roll`: `k=210, c=15` | Instant velocity recoil spike + smooth exponential settling |
| **Character springs** | `body_sx/sy`: `k=340, c=19` · `head_lag`: `k=190, c=12` · `coat_sway`: `k=120, c=9` | Snappy volume-preserving squash & natural secondary whip |
| **Anticipation → Slam** | Pull-back stretch (`sx=0.94, sy=1.06`) → quadratic slam (`u²`) + smear crescent | Makes tool swings feel fast and heavy |
| **Hit-Stop & Squash** | `0.075 s` (~2f) on ground impact · `0.12 s` (~3f) on metallic recoil · squash `(1.15, 0.85)` | Sells punchy physical weight like classic anime/feature animation |
| **Recoil Hop** | `hop_vy = -560 px/s`, `gravity = 2250 px/s²`, landing squash `(1.16, 0.85)` | Visceral surprise/knockback beat |
| **Ballistic Debris** | `g = 2050 px/s²`, drag `0.975–0.992`, restitution `0.18–0.48` (max 2 bounces) + ripple rings | Faceted rotating clay chunks, water streaks & sparks from live tool tip |
| **Secondary Props** | Pendulum ODE (`-14.5 sin θ - 0.85 ω + wind`) · Reveal card spring (`k=145, c=13.5`) | Living wind-blown lanterns & bouncy Polaroid pop-ins |
| **Subtitle & Title Safe** | Subtitles `y ≈ 1495–1505 px` (`78%`) · Title card `y ≈ 22%` open sky | Zero collision with boots, props, moon/gate, or Instagram bottom UI |
