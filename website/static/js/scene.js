// Draws a model.js (MESH_Q, VIEW, MESHES) the way the full viewer does: same
// materials and edge lines, with the lights a little lower so light colours keep their shading. Used by the turntable on a part's page and
// by render/still.html for the pictures. geometry() is the one in
// tools/viewer3d/template.html.
function partScene(canvas) {
  const b64 = s => { const bin = atob(s); const u = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); return u.buffer; };
  const COS = Math.cos(32 * Math.PI / 180);
  function geometry(m) {
    const P = new Int16Array(b64(m.p));
    const I = m.w === 2 ? new Uint16Array(b64(m.i)) : new Uint32Array(b64(m.i));
    const n = I.length, nt = n / 3, nv = P.length / 3;
    const fn = new Float32Array(n);
    for (let t = 0; t < nt; t++) {
      const a = I[3 * t] * 3, b = I[3 * t + 1] * 3, c = I[3 * t + 2] * 3;
      const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2];
      const vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
      const x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx;
      const l = Math.hypot(x, y, z) || 1; fn[3 * t] = x / l; fn[3 * t + 1] = y / l; fn[3 * t + 2] = z / l;
    }
    const cnt = new Uint32Array(nv + 1);
    for (let k = 0; k < n; k++) cnt[I[k] + 1]++;
    for (let v = 0; v < nv; v++) cnt[v + 1] += cnt[v];
    const adj = new Uint32Array(n), fill = cnt.slice(0, nv);
    for (let k = 0; k < n; k++) adj[fill[I[k]]++] = (k / 3) | 0;
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3);
    for (let k = 0; k < n; k++) {
      const v = I[k], t = (k / 3) | 0;
      for (let j = 0; j < 3; j++) pos[3 * k + j] = P[3 * v + j] * MESH_Q;
      let sx = 0, sy = 0, sz = 0;
      for (let j = cnt[v]; j < cnt[v + 1]; j++) {
        const f = adj[j];
        if (fn[3 * t] * fn[3 * f] + fn[3 * t + 1] * fn[3 * f + 1] + fn[3 * t + 2] * fn[3 * f + 2] > COS) { sx += fn[3 * f]; sy += fn[3 * f + 1]; sz += fn[3 * f + 2]; }
      }
      const l = Math.hypot(sx, sy, sz) || 1; nor[3 * k] = sx / l; nor[3 * k + 1] = sy / l; nor[3 * k + 2] = sz / l;
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(nor, 3));
    return g;
  }

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: !!window.STILL });
  renderer.setClearColor(0x000000, 0);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, 1, 20000);
  camera.up.set(0, 0, 1);
  scene.add(camera);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x8a8f94, 0.7));
  const key = new THREE.DirectionalLight(0xffffff, 0.62); key.position.set(-0.4, 0.6, 1); camera.add(key);
  const fill = new THREE.DirectionalLight(0xffffff, 0.15); fill.position.set(30, -20, 60); scene.add(fill);

  const box = new THREE.Box3(), points = [];
  VIEW.groups.flatMap(g => g.items).filter(it => it.mode !== 'off').forEach(it => it.meshes.forEach(([name, color]) => {
    const g = geometry(MESHES[name]), ghost = it.mode === 'ghost';
    scene.add(new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color, roughness: 0.7, metalness: 0, polygonOffset: true,
      polygonOffsetFactor: 1, polygonOffsetUnits: 1, transparent: ghost, opacity: ghost ? 0.22 : 1, depthWrite: !ghost })));
    scene.add(new THREE.LineSegments(new THREE.EdgesGeometry(g, 28),
      new THREE.LineBasicMaterial({ color: 0x1d2226, transparent: true, opacity: ghost ? 0.2 : 0.35 })));
    g.computeBoundingBox(); box.union(g.boundingBox); points.push(g.attributes.position.array);
  }));
  const target = box.getCenter(new THREE.Vector3());
  const iso = new THREE.Vector3(...VIEW.iso).normalize();

  // the widest the model gets about its vertical axis, and its height
  let radius = 0;
  points.forEach(p => { for (let i = 0; i < p.length; i += 3) radius = Math.max(radius, Math.hypot(p[i] - target.x, p[i + 1] - target.y)); });
  const half = (box.max.z - box.min.z) / 2;

  function size(w, h) { renderer.setSize(w, h, false); camera.aspect = w / h; camera.updateProjectionMatrix(); }
  const draw = () => renderer.render(scene, camera);

  // camera distance at which the model stays in the frame all the way round
  function turntableView() {
    const ty = Math.tan(camera.fov * Math.PI / 360), tx = ty * camera.aspect;
    const s = Math.abs(iso.z), c = Math.hypot(iso.x, iso.y);
    const dist = 1.06 * Math.max(radius / tx, (half * c + radius * s) / ty) + radius * c;
    camera.position.copy(target).addScaledVector(iso, dist);
    camera.lookAt(target);
    return target;
  }

  // tight isometric framing: centre the silhouette, then move in until it fills `fill` of the picture
  function stillView(fillTo = 0.9) {
    camera.fov = 8; camera.updateProjectionMatrix();   // nearly parallel, so it reads as isometric
    let dist = 20 * Math.max(radius, half), at = target.clone();
    const v = new THREE.Vector3();
    for (let pass = 0; pass < 6; pass++) {
      camera.position.copy(at).addScaledVector(iso, dist); camera.lookAt(at); camera.updateMatrixWorld();
      let x0 = 9, x1 = -9, y0 = 9, y1 = -9;
      points.forEach(p => { for (let i = 0; i < p.length; i += 3) {
        v.set(p[i], p[i + 1], p[i + 2]).project(camera);
        x0 = Math.min(x0, v.x); x1 = Math.max(x1, v.x); y0 = Math.min(y0, v.y); y1 = Math.max(y1, v.y);
      } });
      const ty = Math.tan(camera.fov * Math.PI / 360) * dist, e = camera.matrixWorld.elements;
      at.addScaledVector(v.set(e[0], e[1], e[2]), (x0 + x1) / 2 * ty * camera.aspect);
      at.addScaledVector(v.set(e[4], e[5], e[6]), (y0 + y1) / 2 * ty);
      dist *= Math.max(x1 - x0, y1 - y0) / 2 / fillTo;
    }
    camera.position.copy(at).addScaledVector(iso, dist); camera.lookAt(at);
  }
  return { renderer, camera, size, draw, turntableView, stillView };
}
