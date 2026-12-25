/**
 * lowpoly_rig_3d.js — Articulated True-3D Low-Poly Faceted Chibi Character Rigs
 *
 * Baked into `hybrid-2d3d-reel-animation` so EVERY true-3D Three.js scene can
 * animate all 6 cast members with real 3D bones, dynamic shadows, and full
 * 360-degree camera orbits—while keeping `assets/expressions/` PNGs available
 * for quick stylized 2D close-up inserts via `character_library.py`.
 *
 * Supported Character IDs:
 *   - indian_man_white_shirt
 *   - indian_woman_kurta
 *   - indian_boy_kid
 *   - indian_uncle_glasses
 *   - indian_grandmother_saree
 *   - city_officer_guard
 *
 * Supported Procedural Animation Clips:
 *   - idle | walk | run | wave | laugh | drink_chai | splash_jump | scold | salute
 */

export const CHARACTER_IDS = [
  'indian_man_white_shirt',
  'indian_woman_kurta',
  'indian_boy_kid',
  'indian_uncle_glasses',
  'indian_grandmother_saree',
  'city_officer_guard',
];

const CHAR_CONFIGS = {
  indian_man_white_shirt: {
    scale: 1.0,
    skin: 0xc98b63,
    shirt: 0xedeae2,
    pants: 0xdccdb6,
    shoe: 0x6b472f,
    hair: 0x262428,
    brows: 0x232024,
    collar: true,
    outfit: 'shirt',
  },
  indian_woman_kurta: {
    scale: 0.96,
    skin: 0xcf916a,
    shirt: 0x5c8f83,
    pants: 0xe6dbc7,
    shoe: 0x4d3428,
    hair: 0x242226,
    brows: 0x222024,
    bun: true,
    bindi: 0xa63434,
    outfit: 'kurta',
  },
  indian_boy_kid: {
    scale: 0.82,
    skin: 0xd2966c,
    shirt: 0xdcb043,
    pants: 0x2c3c58,
    shoe: 0x3b3d44,
    hair: 0x252328,
    brows: 0x232126,
    spikyHair: true,
    shorts: true,
    outfit: 'tshirt',
  },
  indian_uncle_glasses: {
    scale: 1.02,
    skin: 0xc68760,
    shirt: 0x89b3d1,
    pants: 0x3a404a,
    shoe: 0x67442d,
    hair: 0x5a5c60,
    brows: 0x3b3c40,
    mustache: 'classic',
    glasses: 'rect',
    collar: true,
    pocket: true,
    outfit: 'shirt',
  },
  indian_grandmother_saree: {
    scale: 0.94,
    skin: 0xcf9672,
    shirt: 0x7b2c3b, // blouse
    saree: 0xeae0cb,
    sareeBorder: 0x822c3a,
    pants: 0xeae0cb,
    shoe: 0x61402c,
    hair: 0xadb1b5,
    brows: 0x808488,
    bun: true,
    glasses: 'round',
    bindi: 0xb62828,
    outfit: 'saree',
  },
  city_officer_guard: {
    scale: 1.03,
    skin: 0xc68860,
    shirt: 0xb8a57a,
    pants: 0xa6946c,
    shoe: 0x242428,
    hair: 0x242327,
    brows: 0x1e1d20,
    mustache: 'handlebar',
    cap: true,
    belt: true,
    pocket: true,
    collar: true,
    outfit: 'uniform',
  },
};

function makeMat(THREE, color, roughness = 0.78, metalness = 0.04) {
  return new THREE.MeshStandardMaterial({
    color,
    roughness,
    metalness,
    flatShading: true,
  });
}

function setCastShadow(obj) {
  obj.traverse((c) => {
    if (c.isMesh) {
      c.castShadow = true;
      c.receiveShadow = true;
    }
  });
}

/**
 * Build a true 3D articulated chibi low-poly rig for the given character ID.
 * Returns `{ root, bones, face, props, config }`.
 */
export function buildCharacterRig(charId, THREE) {
  const cfg = CHAR_CONFIGS[charId] || CHAR_CONFIGS.indian_man_white_shirt;

  const matSkin = makeMat(THREE, cfg.skin, 0.72);
  const matShirt = makeMat(THREE, cfg.shirt, 0.80);
  const matPants = makeMat(THREE, cfg.pants, 0.82);
  const matShoe = makeMat(THREE, cfg.shoe, 0.65);
  const matHair = makeMat(THREE, cfg.hair, 0.84);
  const matBrow = makeMat(THREE, cfg.brows, 0.85);
  const matEye = makeMat(THREE, 0x19171c, 0.35);
  const matMouth = makeMat(THREE, 0x4b2422, 0.7);
  const matWhite = makeMat(THREE, 0xf2eee6, 0.55);

  const root = new THREE.Group();
  root.scale.setScalar(cfg.scale);
  root.name = `rig_${charId}`;

  // --- PELVIS (hip pivot at y = 0.56) ---
  const pelvis = new THREE.Group();
  pelvis.position.set(0, 0.56, 0);
  root.add(pelvis);

  const hipMesh = new THREE.Mesh(new THREE.BoxGeometry(0.46, 0.16, 0.30), matPants);
  pelvis.add(hipMesh);

  // --- TORSO (spine pivot above pelvis) ---
  const torso = new THREE.Group();
  torso.position.set(0, 0.08, 0);
  pelvis.add(torso);

  const bodyH = cfg.outfit === 'kurta' ? 0.50 : 0.44;
  const torsoGeo = new THREE.CylinderGeometry(0.24, 0.27, bodyH, 7);
  torsoGeo.scale(1.05, 1.0, 0.76);
  const torsoMesh = new THREE.Mesh(torsoGeo, cfg.outfit === 'saree' ? makeMat(THREE, cfg.saree, 0.82) : matShirt);
  torsoMesh.position.y = bodyH / 2;
  torso.add(torsoMesh);

  // Outfit details
  if (cfg.outfit === 'kurta') {
    const skirtGeo = new THREE.CylinderGeometry(0.26, 0.30, 0.24, 7);
    skirtGeo.scale(1.06, 1.0, 0.78);
    const skirt = new THREE.Mesh(skirtGeo, matShirt);
    skirt.position.y = 0.02;
    torso.add(skirt);
  }
  if (cfg.outfit === 'saree') {
    const borderMat = makeMat(THREE, cfg.sareeBorder, 0.78);
    const blouse = new THREE.Mesh(new THREE.BoxGeometry(0.48, 0.22, 0.32), matShirt);
    blouse.position.y = 0.34;
    torso.add(blouse);
    // Diagonal draped pallu sash across chest
    const pallu = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.56, 0.36), makeMat(THREE, cfg.saree, 0.82));
    pallu.position.set(-0.04, 0.25, 0.01);
    pallu.rotation.z = -0.52;
    torso.add(pallu);
    const sashTrim = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.56, 0.37), borderMat);
    sashTrim.position.set(0.05, 0.25, 0.01);
    sashTrim.rotation.z = -0.52;
    torso.add(sashTrim);
    // Lower pleated saree skirt covering upper legs
    const sSkirt = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.27, 0.44, 8), makeMat(THREE, cfg.saree, 0.82));
    sSkirt.scale.set(1.05, 1.0, 0.78);
    sSkirt.position.y = -0.22;
    pelvis.add(sSkirt);
    const sHem = new THREE.Mesh(new THREE.CylinderGeometry(0.268, 0.276, 0.07, 8), borderMat);
    sHem.scale.set(1.05, 1.0, 0.78);
    sHem.position.y = -0.42;
    pelvis.add(sHem);
  }
  if (cfg.collar) {
    const colL = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.06, 0.06), matShirt);
    colL.position.set(-0.08, bodyH, 0.17); colL.rotation.z = -0.3; torso.add(colL);
    const colR = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.06, 0.06), matShirt);
    colR.position.set(0.08, bodyH, 0.17); colR.rotation.z = 0.3; torso.add(colR);
  }
  if (cfg.pocket) {
    const pck = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.10, 0.03), makeMat(THREE, cfg.shirt - 0x0a0a0a, 0.85));
    pck.position.set(0.11, bodyH * 0.68, 0.20); torso.add(pck);
  }
  if (cfg.belt) {
    const belt = new THREE.Mesh(new THREE.BoxGeometry(0.52, 0.065, 0.36), makeMat(THREE, 0x2a2320, 0.6));
    belt.position.y = 0.04; torso.add(belt);
    const bkl = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.07, 0.04), makeMat(THREE, 0xd8b24c, 0.3, 0.8));
    bkl.position.set(0, 0.04, 0.185); torso.add(bkl);
    // Shoulder epaulettes
    for (const sx of [-0.21, 0.21]) {
      const ep = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.03, 0.09), makeMat(THREE, 0x8f7e58, 0.7));
      ep.position.set(sx, bodyH - 0.01, 0); torso.add(ep);
    }
  }

  // --- NECK & HEAD (oversized chibi ~52% height!) ---
  const neck = new THREE.Group();
  neck.position.set(0, bodyH + 0.02, 0);
  torso.add(neck);

  const neckCyl = new THREE.Mesh(new THREE.CylinderGeometry(0.10, 0.12, 0.10, 7), matSkin);
  neckCyl.position.y = 0.04;
  neck.add(neckCyl);

  const head = new THREE.Group();
  head.position.set(0, 0.08, 0);
  neck.add(head);

  // Faceted chunky chibi head
  const headGeo = new THREE.IcosahedronGeometry(0.41, 1);
  headGeo.scale(1.04, 0.94, 0.95);
  const headMesh = new THREE.Mesh(headGeo, matSkin);
  headMesh.position.y = 0.38;
  head.add(headMesh);

  // Ears
  for (const ex of [-0.41, 0.41]) {
    const ear = new THREE.Mesh(new THREE.IcosahedronGeometry(0.095, 0), matSkin);
    ear.scale.set(0.6, 1.0, 0.75);
    ear.position.set(ex, 0.36, 0.0);
    head.add(ear);
  }

  // Cute faceted nose
  const nose = new THREE.Mesh(new THREE.BoxGeometry(0.085, 0.09, 0.09), matSkin);
  nose.position.set(0, 0.34, 0.385);
  nose.rotation.x = 0.2;
  head.add(nose);

  // Eyes (left & right pivot groups for blink/squint scaling)
  const leftEye = new THREE.Mesh(new THREE.BoxGeometry(0.115, 0.135, 0.05), matEye);
  leftEye.position.set(-0.15, 0.41, 0.355);
  head.add(leftEye);
  const rightEye = new THREE.Mesh(new THREE.BoxGeometry(0.115, 0.135, 0.05), matEye);
  rightEye.position.set(0.15, 0.41, 0.355);
  head.add(rightEye);

  // Tiny eye glints
  for (const gx of [-0.175, 0.125]) {
    const gl = new THREE.Mesh(new THREE.BoxGeometry(0.032, 0.036, 0.02), matWhite);
    gl.position.set(gx, 0.44, 0.38);
    head.add(gl);
  }

  // Eyebrows (expressive tilt & lift)
  const leftBrow = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.042, 0.04), matBrow);
  leftBrow.position.set(-0.155, 0.525, 0.35);
  head.add(leftBrow);
  const rightBrow = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.042, 0.04), matBrow);
  rightBrow.position.set(0.155, 0.525, 0.35);
  head.add(rightBrow);

  // Mouth (scales for smile / laugh / open / O)
  const mouth = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.042, 0.04), matMouth);
  mouth.position.set(0, 0.22, 0.365);
  head.add(mouth);

  // Bindi
  if (cfg.bindi) {
    const bindi = new THREE.Mesh(new THREE.SphereGeometry(0.026, 6, 5), makeMat(THREE, cfg.bindi, 0.5));
    bindi.position.set(0, 0.535, 0.37);
    head.add(bindi);
  }

  // Beard / Mustache
  if (cfg.beard) {
    const bMat = makeMat(THREE, cfg.beard, 0.86);
    // Keep mouth cleanly visible above the chin beard
    mouth.position.z = 0.378;
    // Contoured jaw-wrapping beard strap hugging the lower face curve
    const jawCurve = new THREE.Mesh(
      new THREE.TorusGeometry(0.325, 0.068, 5, 10, Math.PI * 0.96),
      bMat
    );
    jawCurve.position.set(0, 0.24, 0.09);
    jawCurve.rotation.x = Math.PI * 0.62;
    jawCurve.rotation.z = Math.PI * 1.02;
    jawCurve.scale.set(1.06, 0.96, 1.02);
    head.add(jawCurve);
    // Softly sculpted chin beard sitting strictly below the mouth
    const chinBeard = new THREE.Mesh(new THREE.IcosahedronGeometry(0.145, 0), bMat);
    chinBeard.scale.set(1.55, 0.68, 0.82);
    chinBeard.position.set(0, 0.135, 0.295);
    head.add(chinBeard);
    // Subtle cheek/jaw sideburns connecting beard up to hairline in front of ears
    for (const sx of [-1, 1]) {
      const sideburn = new THREE.Mesh(new THREE.BoxGeometry(0.068, 0.20, 0.09), bMat);
      sideburn.position.set(sx * 0.355, 0.30, 0.14);
      sideburn.rotation.z = sx * 0.18;
      sideburn.rotation.y = -sx * 0.35;
      head.add(sideburn);
    }
    // Neat two-wing trimmed mustache framing upper lip above the mouth
    for (const sx of [-1, 1]) {
      const wing = new THREE.Mesh(new THREE.BoxGeometry(0.115, 0.044, 0.055), bMat);
      wing.position.set(sx * 0.062, 0.272, 0.376);
      wing.rotation.z = -sx * 0.14;
      wing.rotation.y = -sx * 0.12;
      head.add(wing);
    }
  } else if (cfg.mustache === 'classic') {
    const mst = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.065, 0.08), makeMat(THREE, 0x3b3838, 0.85));
    mst.position.set(0, 0.28, 0.375);
    head.add(mst);
  } else if (cfg.mustache === 'handlebar') {
    const hmMat = makeMat(THREE, 0x1e1d20, 0.82);
    const mc = new THREE.Mesh(new THREE.BoxGeometry(0.26, 0.075, 0.09), hmMat);
    mc.position.set(0, 0.28, 0.375); head.add(mc);
    for (const sx of [-1, 1]) {
      const tip = new THREE.Mesh(new THREE.ConeGeometry(0.04, 0.14, 5), hmMat);
      tip.position.set(sx * 0.18, 0.295, 0.37);
      tip.rotation.z = -sx * 1.15;
      head.add(tip);
    }
  }

  // Glasses
  if (cfg.glasses === 'rect') {
    const gMat = makeMat(THREE, 0x26262a, 0.4, 0.2);
    for (const gx of [-0.155, 0.155]) {
      const rim = new THREE.Mesh(new THREE.TorusGeometry(0.115, 0.022, 6, 4), gMat);
      rim.rotation.z = Math.PI / 4;
      rim.position.set(gx, 0.41, 0.382);
      rim.scale.set(1.1, 0.85, 1.0);
      head.add(rim);
    }
    const bridge = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.025, 0.03), gMat);
    bridge.position.set(0, 0.42, 0.386); head.add(bridge);
  } else if (cfg.glasses === 'round') {
    const gMat = makeMat(THREE, 0x5c5b60, 0.3, 0.6);
    for (const gx of [-0.155, 0.155]) {
      const rim = new THREE.Mesh(new THREE.TorusGeometry(0.11, 0.015, 8, 16), gMat);
      rim.position.set(gx, 0.41, 0.382);
      head.add(rim);
    }
    const bridge = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.018, 0.025), gMat);
    bridge.position.set(0, 0.42, 0.386); head.add(bridge);
  }

  // Hair cap (covers top + back of head cleanly!)
  const hairCapGeo = new THREE.IcosahedronGeometry(0.435, 1);
  hairCapGeo.scale(1.06, 0.86, 1.02);
  const hairCap = new THREE.Mesh(hairCapGeo, matHair);
  hairCap.position.set(0, 0.48, -0.06);
  head.add(hairCap);
  if (cfg.bun) {
    const bun = new THREE.Mesh(new THREE.IcosahedronGeometry(0.16, 1), matHair);
    bun.position.set(0, 0.34, -0.44);
    head.add(bun);
  }
  if (cfg.spikyHair) {
    for (const [hx, hy, hz, rz] of [[-0.16, 0.78, 0.16, 0.4], [0.0, 0.81, 0.18, 0.05], [0.16, 0.77, 0.14, -0.35]]) {
      const sp = new THREE.Mesh(new THREE.ConeGeometry(0.10, 0.24, 5), matHair);
      sp.position.set(hx, hy, hz); sp.rotation.set(0.45, 0, rz); head.add(sp);
    }
  }
  // Peaked Officer Visor Cap
  if (cfg.cap) {
    const capMat = makeMat(THREE, 0xc3b289, 0.78);
    const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.41, 0.20, 10), capMat);
    crown.position.set(0, 0.74, -0.02); head.add(crown);
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.415, 0.415, 0.07, 10), makeMat(THREE, 0x3b352c, 0.7));
    band.position.set(0, 0.65, -0.02); head.add(band);
    const visor = new THREE.Mesh(new THREE.BoxGeometry(0.56, 0.035, 0.28), makeMat(THREE, 0x262428, 0.35));
    visor.position.set(0, 0.635, 0.38); visor.rotation.x = 0.24; head.add(visor);
    const badge = new THREE.Mesh(new THREE.OctahedronGeometry(0.055, 0), makeMat(THREE, 0xd9b54c, 0.28, 0.85));
    badge.position.set(0, 0.75, 0.425); head.add(badge);
  }

  // --- ARMS (Shoulder -> UpperArm -> Forearm -> Hand) ---
  function makeArm(side) {
    const s = side === 'left' ? -1 : 1;
    const shoulder = new THREE.Group();
    shoulder.position.set(s * 0.28, bodyH - 0.05, 0);
    torso.add(shoulder);

    const sleeve = new THREE.Mesh(new THREE.CylinderGeometry(0.095, 0.082, 0.20, 7), matShirt);
    sleeve.position.y = -0.10;
    shoulder.add(sleeve);

    const forearm = new THREE.Group();
    forearm.position.set(0, -0.20, 0);
    shoulder.add(forearm);

    const armMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.068, 0.060, 0.20, 7), matSkin);
    armMesh.position.y = -0.10;
    forearm.add(armMesh);

    const hand = new THREE.Group();
    hand.position.set(0, -0.22, 0);
    forearm.add(hand);

    const handMesh = new THREE.Mesh(new THREE.IcosahedronGeometry(0.072, 0), matSkin);
    hand.add(handMesh);

    return { shoulder, forearm, hand };
  }
  const leftArm = makeArm('left');
  const rightArm = makeArm('right');

  // Optional held Chai Cup attached to right hand socket (hidden unless drinking chai!)
  const chaiCup = new THREE.Group();
  const cBody = new THREE.Mesh(new THREE.CylinderGeometry(0.075, 0.058, 0.11, 10), matWhite);
  cBody.position.set(0, -0.02, 0.08);
  chaiCup.add(cBody);
  const cLiq = new THREE.Mesh(new THREE.CylinderGeometry(0.065, 0.065, 0.015, 10), makeMat(THREE, 0x9b5a2c, 0.25));
  cLiq.position.set(0, 0.032, 0.08);
  chaiCup.add(cLiq);
  chaiCup.visible = false;
  rightArm.hand.add(chaiCup);

  // --- LEGS (Hip -> Thigh -> Shin -> Foot) ---
  function makeLeg(side) {
    const s = side === 'left' ? -1 : 1;
    const hip = new THREE.Group();
    hip.position.set(s * 0.125, -0.04, 0);
    pelvis.add(hip);

    const thighMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.095, 0.085, 0.26, 7), matPants);
    thighMesh.position.y = -0.13;
    hip.add(thighMesh);

    const shin = new THREE.Group();
    shin.position.set(0, -0.26, 0);
    hip.add(shin);

    const shinMat = cfg.shorts ? matSkin : matPants;
    const shinMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.078, 0.068, 0.24, 7), shinMat);
    shinMesh.position.y = -0.12;
    shin.add(shinMesh);

    const foot = new THREE.Group();
    foot.position.set(0, -0.24, 0.02);
    shin.add(foot);

    const shoe = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.075, 0.23), matShoe);
    shoe.position.set(0, -0.01, 0.04);
    foot.add(shoe);

    return { hip, shin, foot };
  }
  const leftLeg = makeLeg('left');
  const rightLeg = makeLeg('right');

  setCastShadow(root);

  return {
    root,
    config: cfg,
    bones: {
      pelvis, torso, neck, head,
      leftShoulder: leftArm.shoulder, leftForearm: leftArm.forearm, leftHand: leftArm.hand,
      rightShoulder: rightArm.shoulder, rightForearm: rightArm.forearm, rightHand: rightArm.hand,
      leftHip: leftLeg.hip, leftShin: leftLeg.shin, leftFoot: leftLeg.foot,
      rightHip: rightLeg.hip, rightShin: rightLeg.shin, rightFoot: rightLeg.foot,
    },
    face: { leftEye, rightEye, leftBrow, rightBrow, mouth },
    props: { chaiCup },
    basePelvisY: 0.56,
  };
}

function resetRig(rig) {
  const b = rig.bones;
  const f = rig.face;
  b.pelvis.position.set(0, rig.basePelvisY, 0);
  b.pelvis.rotation.set(0, 0, 0);
  b.pelvis.scale.set(1, 1, 1);
  b.torso.rotation.set(0, 0, 0);
  b.torso.scale.set(1, 1, 1);
  b.head.rotation.set(0, 0, 0);
  b.leftShoulder.rotation.set(0, 0, -0.12);
  b.leftForearm.rotation.set(-0.08, 0, 0);
  b.rightShoulder.rotation.set(0, 0, 0.12);
  b.rightForearm.rotation.set(-0.08, 0, 0);
  b.leftHip.rotation.set(0, 0, 0);
  b.leftShin.rotation.set(0, 0, 0);
  b.rightHip.rotation.set(0, 0, 0);
  b.rightShin.rotation.set(0, 0, 0);
  f.leftEye.scale.set(1, 1, 1);
  f.rightEye.scale.set(1, 1, 1);
  f.leftBrow.position.y = 0.525; f.leftBrow.rotation.z = 0;
  f.rightBrow.position.y = 0.525; f.rightBrow.rotation.z = 0;
  f.mouth.scale.set(1, 1, 1);
  rig.props.chaiCup.visible = false;
}

/**
 * Drive a character rig's bones & face procedurally at timestamp `t` (seconds).
 */
export function animateRig(rig, clip = 'idle', t = 0, phase = 0) {
  resetRig(rig);
  const b = rig.bones;
  const f = rig.face;
  const tt = t + phase;

  // Periodic natural eye blink
  const blinkC = (tt % 3.4);
  const blink = blinkC > 3.24 ? 0.14 : 1.0;

  // Gentle breathing baseline
  b.torso.scale.y = 1.0 + Math.sin(tt * 2.2) * 0.018;
  f.leftEye.scale.y = blink;
  f.rightEye.scale.y = blink;

  if (clip === 'idle') {
    b.head.rotation.y = Math.sin(tt * 0.9) * 0.14;
    b.head.rotation.x = Math.sin(tt * 1.4) * 0.04;
    b.leftShoulder.rotation.z = -0.14 - Math.sin(tt * 2.0) * 0.03;
    b.rightShoulder.rotation.z = 0.14 + Math.sin(tt * 2.0) * 0.03;
    f.mouth.scale.set(1.1, 0.9, 1);
  } else if (clip === 'walk') {
    const s = Math.sin(tt * 6.5);
    const c = Math.cos(tt * 6.5);
    b.pelvis.position.y = rig.basePelvisY + Math.abs(s) * 0.06;
    b.torso.rotation.y = s * 0.14;
    b.torso.rotation.x = 0.08;
    b.leftHip.rotation.x = s * 0.55;
    b.rightHip.rotation.x = -s * 0.55;
    b.leftShin.rotation.x = Math.max(0, -c) * 0.55;
    b.rightShin.rotation.x = Math.max(0, c) * 0.55;
    b.leftShoulder.rotation.x = -s * 0.45;
    b.rightShoulder.rotation.x = s * 0.45;
    b.leftForearm.rotation.x = -0.25;
    b.rightForearm.rotation.x = -0.25;
  } else if (clip === 'run') {
    const s = Math.sin(tt * 11.5);
    const c = Math.cos(tt * 11.5);
    b.pelvis.position.y = rig.basePelvisY + Math.abs(s) * 0.16;
    b.torso.rotation.x = 0.28;
    b.torso.rotation.y = s * 0.22;
    b.leftHip.rotation.x = s * 0.85;
    b.rightHip.rotation.x = -s * 0.85;
    b.leftShin.rotation.x = Math.max(0, -c) * 0.95;
    b.rightShin.rotation.x = Math.max(0, c) * 0.95;
    b.leftShoulder.rotation.x = -s * 0.85;
    b.rightShoulder.rotation.x = s * 0.85;
    b.leftForearm.rotation.x = -1.15;
    b.rightForearm.rotation.x = -1.15;
    f.mouth.scale.set(1.25, 1.5, 1);
  } else if (clip === 'wave') {
    b.rightShoulder.rotation.z = 2.65;
    b.rightShoulder.rotation.x = -0.18;
    b.rightForearm.rotation.z = 0.28 + Math.sin(tt * 8.0) * 0.38;
    b.head.rotation.z = -0.08 + Math.sin(tt * 2.5) * 0.05;
    f.leftBrow.position.y = 0.55; f.rightBrow.position.y = 0.55;
    f.mouth.scale.set(1.3, 1.25, 1);
  } else if (clip === 'laugh') {
    const bounce = Math.abs(Math.sin(tt * 9.0));
    b.pelvis.position.y = rig.basePelvisY + bounce * 0.06;
    b.torso.rotation.x = -0.12 - bounce * 0.06;
    b.head.rotation.x = -0.18 + bounce * 0.05;
    b.leftShoulder.rotation.z = -0.52 - bounce * 0.14;
    b.rightShoulder.rotation.z = 0.52 + bounce * 0.14;
    b.leftForearm.rotation.x = -0.8;
    b.rightForearm.rotation.x = -0.8;
    f.leftEye.scale.y = 0.18; f.rightEye.scale.y = 0.18;
    f.mouth.scale.set(1.5, 2.3, 1);
  } else if (clip === 'drink_chai') {
    rig.props.chaiCup.visible = true;
    const sip = (Math.sin(tt * 1.9) + 1) * 0.5; // 0 = rest, 1 = sip at lips
    b.rightShoulder.rotation.x = -0.65 - sip * 0.85;
    b.rightShoulder.rotation.z = 0.18;
    b.rightForearm.rotation.x = -0.95 - sip * 0.45;
    b.head.rotation.x = -sip * 0.22;
    f.leftEye.scale.y = sip > 0.72 ? 0.22 : blink;
    f.rightEye.scale.y = sip > 0.72 ? 0.22 : blink;
    f.mouth.scale.set(1.15, 0.9, 1);
  } else if (clip === 'splash_jump') {
    const hop = Math.sin(tt * 5.8);
    if (hop >= 0) {
      b.pelvis.position.y = rig.basePelvisY + hop * 0.36;
      b.pelvis.scale.set(0.95, 1.06, 0.95);
      b.leftShoulder.rotation.z = -2.2;
      b.rightShoulder.rotation.z = 2.2;
      b.leftHip.rotation.x = -0.25 * hop;
      b.rightHip.rotation.x = -0.25 * hop;
      b.leftShin.rotation.x = 0.45 * hop;
      b.rightShin.rotation.x = 0.45 * hop;
    } else {
      const sq = -hop;
      b.pelvis.position.y = rig.basePelvisY - sq * 0.08;
      b.pelvis.scale.set(1.0 + sq * 0.11, 1.0 - sq * 0.10, 1.0 + sq * 0.11);
      b.leftShoulder.rotation.z = -1.1;
      b.rightShoulder.rotation.z = 1.1;
    }
    f.leftEye.scale.y = 0.22; f.rightEye.scale.y = 0.22;
    f.mouth.scale.set(1.5, 2.2, 1);
  } else if (clip === 'scold') {
    b.torso.rotation.x = 0.12;
    b.leftShoulder.rotation.z = -0.78; b.leftForearm.rotation.z = 0.9;
    b.rightShoulder.rotation.x = -1.35;
    b.rightForearm.rotation.x = Math.sin(tt * 9.0) * 0.22;
    b.head.rotation.y = Math.sin(tt * 6.0) * 0.16;
    f.leftBrow.rotation.z = -0.35; f.rightBrow.rotation.z = 0.35;
    f.leftBrow.position.y = 0.50; f.rightBrow.position.y = 0.50;
    f.mouth.scale.set(1.15, 1.5, 1);
  } else if (clip === 'salute') {
    b.torso.rotation.x = -0.04;
    b.rightShoulder.rotation.z = 1.75;
    b.rightShoulder.rotation.x = -0.55;
    b.rightForearm.rotation.z = 1.38;
    b.rightForearm.rotation.x = -0.25;
    b.head.rotation.y = Math.sin(tt * 0.8) * 0.06;
    f.mouth.scale.set(1.15, 0.95, 1);
  }
}
