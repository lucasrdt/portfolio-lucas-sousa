  /* ---------- hub de integrações: fios entre os cartões e a esfera ---------- */
  const hub = (() => {
    const root = $('hub');
    if (!root) return { measure() {} };
    const wires = $('hubWires'), orb = root.querySelector('.orb'), cards = [...root.querySelectorAll('.hub__card')];
    const f = n => n.toFixed(1);
    let cur = -1, timer = 0, live = false, hold = false;

    function set(i) {
      cur = i;
      cards.forEach((c, k) => c.classList.toggle('is-on', k === i));
      wires.querySelectorAll('[data-i]').forEach(w => w.classList.toggle('is-on', +w.dataset.i === i));
    }
    const replay = cls => { root.classList.remove(cls); void root.offsetWidth; root.classList.add(cls); };
    function go(i) {
      set(i);
      if (!reduce) { replay('is-hit'); replay('is-drop'); }
      schedule(2600);
    }
    function schedule(ms) {
      clearTimeout(timer);
      if (live && !hold && !reduce) timer = setTimeout(() => go((cur + 1) % cards.length), ms);
    }
    function measure() {
      if (getComputedStyle(wires).display === 'none') return;
      const t = root.getBoundingClientRect(), o = orb.getBoundingClientRect();
      if (!t.width || !o.width) return;
      const R = o.width / 2, cx = o.left - t.left + R, cy = o.top - t.top + R;
      let d = '';
      cards.forEach((c, i) => {
        const p = c.querySelector('.hub__port').getBoundingClientRect();
        const ax = p.left - t.left + p.width / 2, ay = p.top - t.top + p.height / 2;
        const side = ax < cx ? -1 : 1, k = i % 3;
        let hx, hy;
        if (k === 1) { hx = cx + side * R * 1.34; hy = cy - .12 * R; }          // o do meio encosta no anel
        else { const a = (k === 0 ? -24 : 24) * Math.PI / 180; hx = cx + side * R * Math.cos(a); hy = cy + R * Math.sin(a); }
        const m = hx - ax, path = `M${f(ax)} ${f(ay)}C${f(ax + .55 * m)} ${f(ay)} ${f(hx - .5 * m)} ${f(hy)} ${f(hx)} ${f(hy)}`;
        d += `<path class="hw" data-i="${i}" d="${path}"/><path class="hw-c" data-i="${i}" pathLength="100" style="--dl:${f(-1.17 * i)}s" d="${path}"/>`;
      });
      wires.setAttribute('viewBox', `0 0 ${f(t.width)} ${f(t.height)}`);
      wires.innerHTML = d;
      wires.querySelectorAll('.hw').forEach(w => {
        const q = w.getPointAtLength(.84 * w.getTotalLength());
        wires.insertAdjacentHTML('beforeend', `<circle class="hw-j" data-i="${w.dataset.i}" r="2.2" cx="${f(q.x)}" cy="${f(q.y)}"/>`);
      });
      set(cur);
    }
    cards.forEach((c, i) => {
      c.addEventListener('pointerenter', () => { hold = true; clearTimeout(timer); if (cur !== i) go(i); clearTimeout(timer); });
      c.addEventListener('pointerleave', () => { hold = false; schedule(3200); });
    });
    new IntersectionObserver(([en]) => {
      live = en.isIntersecting;
      root.classList.toggle('is-live', live);
      if (!live) clearTimeout(timer);
      else if (cur < 0 && !reduce) timer = setTimeout(() => go(0), 700);
      else schedule(1600);
    }, { threshold: .2 }).observe(root);
    measure();
    return { measure };
  })();
