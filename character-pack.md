# Low-Poly Faceted Character Pack (`assets/characters/`)

Six matching **chunky low-poly faceted 3D chibi turnaround sheets** (front, right profile, back, 3/4 seated pose on a matte grey cube; `#D9D9D9` neutral studio backdrop). Use these directly as:
- **Image-to-3D / Blender modeling references** (exact orthographic proportions across front/side/back views)
- **Three.js / 2.5D billboard sprite cutouts** (crop front/profile/seated quarters and key out `#D9D9D9` neutral background)
- **Style-lock references** (`ImagePaths`) when generating new outfits, expressions, or props so every Reel shares one unmistakable studio cast!

## Cast Catalog

| ID | File | Design Summary | Ideal Storytelling Roles |
| :--- | :--- | :--- | :--- |
| **`indian_man_white_shirt`** | `assets/characters/indian_man_white_shirt.png` | Original reference character. White collared shirt, cream trousers, sandals, trimmed beard & dark hair. | Narrator, everyday hero, engineer, commuter, brother, protagonist. |
| **`indian_woman_kurta`** | `assets/characters/indian_woman_kurta.jpg` | Muted teal-green collared kurta, cream pants, flat sandals, neat low hair bun, tiny bindi. | Wife, sister, doctor, teacher, co-worker, emotional lead. |
| **`indian_boy_kid`** | `assets/characters/indian_boy_kid.jpg` | ~9-year-old boy in warm mustard-yellow t-shirt, dark navy shorts, white/grey sneakers, messy dark hair. | Young son, curious kid, student, flashback/childhood lead. |
| **`indian_uncle_glasses`** | `assets/characters/indian_uncle_glasses.jpg` | Light sky-blue button-up shirt w/ pocket, dark slate trousers, sandals, thick mustache, salt-and-pepper hair, dark rectangular glasses. | Indian dad/uncle, shopkeeper, tech-explainer comedy lead (`WhatsApp SIM` style). |
| **`indian_grandmother_saree`** | `assets/characters/indian_grandmother_saree.jpg` | Warm cream saree w/ muted maroon border, maroon blouse, silver-grey bun, thin round glasses, small red bindi. | *Dadi/Nani*, wise elder, heartwarming family stories. |
| **`city_officer_guard`** | `assets/characters/city_officer_guard.jpg` | Crisp khaki uniform shirt & trousers, dark belt, laced boots, peaked visor cap w/ badge, thick handlebar mustache. | Police/railway/border officer, authority figure, historical soldier proxy. |

## Generating Additional Matching Characters

Whenever a script needs a new role (e.g., pilot, astronaut, farmer, chef, doctor), pass `assets/characters/indian_man_white_shirt.png` as the style reference and keep these locked prompt constraints:
- *"Exact same chunky low-poly faceted 3D chibi character turnaround sheet style as the attached reference image (flat-shaded triangular and quad polygon facets, matte clay-vinyl finish, oversized head ~52% of total height, big solid dark blocky eyes, soft neutral studio light grey background #D9D9D9, soft contact shadows on floor)."*
- *"Four views arranged side by side from left to right: (1) front standing view, (2) right side profile standing view, (3) back standing view, (4) three-quarter seated view sitting on a small simple matte grey cube."*
- Save the new file under `assets/characters/<role_id>.jpg` and add a row to the table above.

## Expression & Pose Art Library (`assets/expressions/`)

Each 3×2 sheet (`3:2` aspect, clean uniform `#D9D9D9` studio background, zero overlap) provides **6 consistent full-body expression + pose pairs**:
1. **Top-Left (`wave`)**: Happy wave / greeting
2. **Top-Center (`laugh`)**: Laughing / joyful bounce
3. **Top-Right (`shock`)**: Surprised / shocked gasp (hands raised)
4. **Bottom-Left (`angry`)**: Angry / scolding / pouting
5. **Bottom-Center (`think`)**: Thinking / worried (hand on chin)
6. **Bottom-Right (`run`)**: Dynamic forward-leaning run / action stride

| ID | File | Status |
| :--- | :--- | :--- |
| **`indian_man_white_shirt`** | `assets/expressions/indian_man_white_shirt_expressions.jpg` | Saved (6 poses) |
| **`indian_woman_kurta`** | `assets/expressions/indian_woman_kurta_expressions.jpg` | Saved (6 poses) |
| **`indian_boy_kid`** | `assets/expressions/indian_boy_kid_expressions.jpg` | Saved (6 poses) |
| **`indian_uncle_glasses`** | `assets/expressions/indian_uncle_glasses_expressions.jpg` | Saved (6 poses) |
| **`indian_grandmother_saree`** | `assets/expressions/indian_grandmother_saree_expressions.jpg` | Saved (6 poses) |
| **`city_officer_guard`** | `assets/expressions/city_officer_guard_expressions.jpg` | Saved (6 poses) |

## Quick Python Usage (`scripts/character_library.py`)

```python
from character_library import (
    load_turnaround_sprite,
    load_expression_sprite,
    blend_sprite_for_scene,
    paste_grounded_character,
)

# Load a pose (auto floodfill cutout + white/silver-safe mask + floor strip cleanup)
spr = load_expression_sprite("indian_grandmother_saree", pose="angry")
spr = blend_sprite_for_scene(spr, ambient_rgb=(252, 236, 214), rim_side="left", rim_strength=0.30)
canvas = paste_grounded_character(canvas, spr, foot_x=540, foot_y=1420, target_h=300)

# Or load a turnaround view ("front", "side", "side_left", "back", "seated")
walk = load_turnaround_sprite("city_officer_guard", view="side")
```

## True 3D Skeletal Rig Library (`scripts/lowpoly_rig_3d.js`)

For true-3D Three.js scenes requiring 360° camera orbits, real limb articulation, blinking, held props (chai cup), and dynamic cast shadows:

```js
import { buildCharacterRig, animateRig } from './scripts/lowpoly_rig_3d.js';

const grandpa = buildCharacterRig('indian_uncle_glasses', THREE);
grandpa.root.position.set(-2.0, 0.56, -3.5);
scene.add(grandpa.root);

// Clips: idle | walk | run | wave | laugh | drink_chai | splash_jump | scold | salute
animateRig(grandpa, 'drink_chai', t, 0.0);
```



