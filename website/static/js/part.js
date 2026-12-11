// A part's page: the turntable, and the full viewer in a dialog.
(() => {
  const stage = document.getElementById('turntable'), canvas = stage.querySelector('canvas');
  const spinBtn = document.getElementById('spin'), link = document.getElementById('open-viewer');
  const dialog = document.getElementById('viewer');
  const SECONDS_PER_TURN = 24;

  // ---------- viewer ----------
  const openViewer = () => {
    const frame = document.createElement('iframe');
    frame.title = '3D viewer'; frame.src = link.href;
    frame.addEventListener('load', () => {
      frame.contentDocument.querySelector('.nav').hidden = true;   // its link leads back to this page
      frame.contentWindow.addEventListener('keydown', e => { if (e.key === 'Escape') dialog.close(); });
    });
    dialog.append(frame);
    dialog.showModal();
    document.documentElement.style.overflow = 'hidden';
  };
  link.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); openViewer();
  });
  document.getElementById('close-viewer').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  dialog.addEventListener('close', () => {
    dialog.querySelector('iframe')?.remove();
    document.documentElement.style.overflow = '';
  });

  // ---------- turntable ----------
  const load = src => new Promise((ok, bad) => {
    const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = bad; document.head.append(s);
  });
  let spinning = !matchMedia('(prefers-reduced-motion: reduce)').matches, visible = true;

  async function start() {
    await load('/vendor/three-0.147.0.min.js');
    await Promise.all([load('/vendor/OrbitControls-0.147.0.js'), load('/js/scene.js'), load(stage.dataset.model)]);
    const s = partScene(canvas);
    s.renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
    const fit = () => s.size(canvas.clientWidth, canvas.clientHeight);
    fit();
    const target = s.turntableView();
    const controls = new THREE.OrbitControls(s.camera, canvas);
    controls.target.copy(target);
    controls.enableZoom = controls.enablePan = false;   // the page scrolls; the full viewer zooms
    canvas.style.touchAction = 'pan-y';
    let needs = true, dragging = false, down = null, last = 0;
    controls.addEventListener('change', () => { needs = true; });
    controls.addEventListener('start', () => { dragging = true; });
    controls.addEventListener('end', () => { dragging = false; });
    new ResizeObserver(() => { fit(); needs = true; }).observe(canvas);

    // a click that isn't a drag opens the full viewer
    canvas.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; });
    canvas.addEventListener('click', e => { if (down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) < 5) openViewer(); });

    const label = () => { spinBtn.textContent = spinning ? 'Pause' : 'Spin'; };
    spinBtn.addEventListener('click', () => { spinning = !spinning; label(); });
    label(); spinBtn.hidden = false;

    const up = new THREE.Vector3(0, 0, 1), arm = new THREE.Vector3();
    requestAnimationFrame(function loop(now) {
      requestAnimationFrame(loop);
      const dt = Math.min(0.1, (now - last) / 1000); last = now;
      if (!visible || dialog.open) return;
      if (spinning && !dragging) {
        arm.copy(s.camera.position).sub(target).applyAxisAngle(up, dt * 2 * Math.PI / SECONDS_PER_TURN);
        s.camera.position.copy(target).add(arm);
        controls.update(); needs = true;
      }
      if (needs) { needs = false; s.draw(); stage.classList.add('live'); }
    });
  }
  new IntersectionObserver(es => { visible = es.at(-1).isIntersecting; }).observe(stage);
  // without WebGL the picture stays
  start().catch(err => { console.warn('turntable:', err); canvas.hidden = true; });
})();
