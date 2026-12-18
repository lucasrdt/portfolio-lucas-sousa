  /* ---------- contorno com aba em SVG (masthead e FAQ) ---------- */
  const rmq = matchMedia('(prefers-reduced-motion: reduce)');
  const canClip = !!(window.CSS && CSS.supports && CSS.supports('clip-path', 'path("M0 0L1 1Z")'));
  // Contorno com aba: o mesmo path SVG recorta o card (clip-path) e é desenhado por cima,
  // com uma linha de luz no topo. Serve ao masthead e às fichas do FAQ.
  function tabbedPath(root, sel, flip) {
    if (!root) return () => {};
    const card = root.querySelector(sel.card), tab = root.querySelector(sel.tab),
          edge = root.querySelector(sel.edge), line = root.querySelector(sel.line),
          lit = root.querySelector(sel.lit), grad = root.querySelector('linearGradient');
    const canClip = window.CSS && CSS.supports && CSS.supports('clip-path', 'path("M0 0L1 1Z")');
    if (!canClip || !card || !tab || !edge) return () => {};   // sem suporte: fica a borda do CSS
    return function draw() {
      const cs = getComputedStyle(root), v = n => parseFloat(cs.getPropertyValue(n)) || 0;
      const tabH = v('--tabH'), tabX = v('--tabX'), tabR = v('--tabR'), fil = v('--filletR'), r = v('--cardR');
      const box = card.getBoundingClientRect(), W = Math.round(box.width), H = Math.round(box.height);
      if (!W || !H) return;
      const tw = Math.min(Math.ceil(tab.getBoundingClientRect().width), W - r - fil - tabX);
      const hasTab = tw >= 90 && tabH > .5 && tabX >= r + fil - .01 && tabH >= tabR + fil - .01;
      const y = n => flip ? H - n : n;                      // flip: aba embaixo
      const M = (x, n) => ['M', x, y(n)], L = (x, n) => ['L', x, y(n)];
      const A = (rad, sw, x, n) => ['A', rad, rad, 0, 0, flip ? 1 - sw : sw, x, y(n)];
      const body = [L(W - r, tabH), A(r, 1, W, tabH + r), L(W, H - r), A(r, 1, W - r, H),
                    L(r, H), A(r, 1, 0, H - r), L(0, tabH + r), A(r, 1, r, tabH)];
      const d = (hasTab
        ? [M(r, tabH), L(tabX - fil, tabH), A(fil, 0, tabX, tabH - fil), L(tabX, tabR), A(tabR, 1, tabX + tabR, 0),
           L(tabX + tw - tabR, 0), A(tabR, 1, tabX + tw, tabR), L(tabX + tw, tabH - fil), A(fil, 0, tabX + tw + fil, tabH),
           ...body]
        : [M(r, tabH), ...body]).flat().join(' ') + ' Z';
      card.style.clipPath = 'path("' + d + '")';
      edge.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      line.setAttribute('d', d);
      lit.setAttribute('d', flip ? 'M ' + r + ' ' + y(H) + ' L ' + (W - r) + ' ' + y(H)
        : hasTab ? 'M ' + (tabX + tw + fil) + ' ' + tabH + ' L ' + (W - r) + ' ' + tabH
        : 'M ' + r + ' ' + tabH + ' L ' + (W - r) + ' ' + tabH);
      if (grad) grad.setAttribute('x2', W);
      root.classList.add(sel.done);
    };
  }
  const MAST_SEL = { card: '.mast__card', tab: '.mast__tab', edge: '.mast__edge', line: '.mast__edge-line', lit: '.mast__edge-lit', done: 'mast--path' };

  /* ---------- masthead: aba recolhe e barra encolhe ao rolar ---------- */
  const mast = $('mast');
  const drawMast = tabbedPath(mast, MAST_SEL, true);   // true: a aba fica embaixo da barra
  const mastMorph = (() => {
    const nav = mast.querySelector('.navlinks'), tab = mast.querySelector('.mast__tab'), wrap = mast.parentElement;
    const litStop = document.querySelector('#mastLit stop:nth-child(2)');
    const ease = (a, b, t) => (t = Math.min(1, Math.max(0, (t - a) / (b - a)))) * t * (3 - 2 * t);
    const mix = (a, b, t) => a + (b - a) * t;
    let full = 0, compact = 0, mobile = false, cur = -1, raf = 0;
    function measure() {
      const cs = getComputedStyle(wrap);
      full = wrap.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      mobile = innerWidth <= 860;
      const gaps = Math.max(0, nav.children.length - 1);
      const gap = parseFloat(getComputedStyle(mast).getPropertyValue('--navGap')) || 32;
      const navW = nav.getBoundingClientRect().width - gaps * (gap - 22);
      const lang = mast.querySelector('.lang'), langW = lang ? lang.getBoundingClientRect().width + parseFloat(getComputedStyle(lang).marginLeft) : 0; compact = mobile ? full : Math.min(full, Math.ceil(6 + tab.getBoundingClientRect().width + 56 + navW + langW + 18));
      if (cur >= 0) apply(cur);
    }
    function apply(t) {
      const barH = mix(mobile ? 52 : 54, mobile ? 48 : 50, ease(.3, 1, t));
      const tabH = (mobile ? 22 : 26) * (1 - ease(0, .6, t));
      const base = mobile ? 10 : 12, tabR = Math.min(base, tabH / 2);
      const set = (k, v) => mast.style.setProperty(k, v);
      set('--barH', barH.toFixed(2) + 'px');
      set('--tabH', tabH.toFixed(2) + 'px');
      set('--tabR', tabR.toFixed(2) + 'px');
      set('--filletR', tabR.toFixed(2) + 'px');
      set('--cardR', mix(base, barH / 2, ease(.5, 1, t)).toFixed(2) + 'px');
      set('--tabX', mix(base * 3, mobile ? 6 : 8, ease(.55, 1, t)).toFixed(2) + 'px');
      set('--navGap', mix(32, 22, ease(.2, 1, t)).toFixed(2) + 'px');
      set('--mastA', mix(.58, .86, t).toFixed(3));
      mast.closest('.masthead').style.setProperty('--fade', ease(0, .7, t).toFixed(3));
      mast.style.width = full ? mix(full, compact, ease(0, 1, t)).toFixed(1) + 'px' : '';
      if (litStop) litStop.setAttribute('stop-opacity', mix(.42, .8, t).toFixed(3));
      drawMast();
    }
    function tick() {
      raf = 0;
      const goal = rmq.matches ? (scrollY > 40 ? 1 : 0) : Math.min(1, Math.max(0, scrollY / 240));
      const next = cur < 0 || rmq.matches ? goal : cur + (goal - cur) * .2;
      const done = Math.abs(goal - next) < .0015;
      cur = done ? goal : next;
      apply(cur);
      if (!done) raf = requestAnimationFrame(tick);
    }
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(tick); }, { passive: true });
    measure();
    tick();
    return { measure };
  })();

  /* ---------- menu mobile (gaveta) ---------- */
  const drawer = $('drawer');
  const menuToggles = [...document.querySelectorAll('#menuBtn, [data-menu]')];
  let menuOpen = false, menuOpener = null;
  function setMenu(open, from) {
    menuOpen = open;
    drawer.classList.toggle('is-open', open);
    drawer.setAttribute('aria-hidden', String(!open));
    drawer.inert = !open;
    menuToggles.forEach(b => { b.setAttribute('aria-expanded', String(open)); b.textContent = open ? ({ en: 'Close', es: 'Cerrar' }[document.documentElement.lang.slice(0, 2)] || 'Fechar') : ({ es: 'Menú' }[document.documentElement.lang.slice(0, 2)] || 'Menu'); });
    document.body.style.overflow = open ? 'hidden' : '';
    if (window.__lenis) open ? window.__lenis.stop() : window.__lenis.start();
    if (open) { menuOpener = from || $('menuBtn'); drawer.querySelector('a').focus(); }
    else if (menuOpener) { menuOpener.focus({ preventScroll: true }); menuOpener = null; }
  }
  drawer.inert = true;
  menuToggles.forEach(b => b.addEventListener('click', () => setMenu(!menuOpen, b)));
  drawer.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && menuOpen) setMenu(false); });

  /* ---------- link ativo no menu e na gaveta ---------- */
  const navA = [...document.querySelectorAll('#mast .navlinks a[href^="#"]:not(.nav-cta), #drawer nav a[href^="#"]')];
  const navTargets = [...new Set(navA.map(a => a.getAttribute('href').slice(1)))].map(id => document.getElementById(id)).filter(Boolean);
  if (navTargets.length && 'IntersectionObserver' in window) {
    const seen = new Set();
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => en.isIntersecting ? seen.add(en.target) : seen.delete(en.target));
      const curSec = navTargets.find(t => seen.has(t));
      const id = curSec ? curSec.id : null;
      navA.forEach(a => (id && a.getAttribute('href') === '#' + id) ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    }, { rootMargin: '-48% 0px -48% 0px' });
    navTargets.forEach(t => io.observe(t));
  }

  /* ---------- marquee ---------- */
  document.querySelectorAll('.marq__track').forEach(track => {
    [...track.childNodes].forEach(node => track.appendChild(node.cloneNode(true)));
  });

  /* ---------- FAQ em fichas ---------- */
  const layoutFaq = (() => {
    const deck = $('fqDeck');
    if (!deck) return () => {};
    const cards = [...deck.querySelectorAll('.fq')];
    const narrow = matchMedia('(max-width: 760px)');
    const draws = cards.map(c => tabbedPath(c, { card: '.fq__card', tab: '.fq__tab', edge: '.fq__edge', line: '.fq__line', lit: '.fq__lit', done: 'fq--path' }, false));
    let order = cards.map((_, i) => i);
    function paint() {
      order.forEach((idx, depth) => {
        const c = cards[idx], front = depth === 0;
        c.style.setProperty('--d', depth);
        c.style.zIndex = String(20 - depth);
        c.classList.toggle('is-front', front);
        c.querySelector('.fq__tab').setAttribute('aria-expanded', String(front));
        const answer = c.querySelector('.fq__a');
        front ? answer.removeAttribute('inert') : answer.setAttribute('inert', '');
      });
    }
    function pull(i, focus) {
      if (order[0] === i) return;
      order = [i, ...order.filter(n => n !== i)];
      const c = cards[i];
      if (!narrow.matches && !rmq.matches && c.animate) {
        c.animate([{ translate: '0 0' }, { translate: '0 -34px', offset: .4 }, { translate: '0 0' }], { duration: 720, easing: 'cubic-bezier(.3, .7, .3, 1)' });
      }
      paint();
      if (focus) c.querySelector('.fq__tab').focus({ preventScroll: true });
    }
    function layout() {
      const W = deck.clientWidth;
      if (!W) return;
      const tw = narrow.matches ? 150 : Math.min(160, (W - 40 - 40 - 10 * (cards.length - 1)) / cards.length);
      cards.forEach((c, i) => {
        c.style.setProperty('--tabW', tw.toFixed(1) + 'px');
        c.style.setProperty('--tabX', (narrow.matches ? 40 : 40 + i * (tw + 10)).toFixed(1) + 'px');
      });
      draws.forEach(draw => draw());
    }
    cards.forEach((c, i) => {
      c.querySelector('.fq__tab').addEventListener('click', () => pull(i));
      c.querySelector('.fq__q').addEventListener('click', () => { if (narrow.matches) pull(i); });
      const next = c.querySelector('.fq__next');
      if (next) next.addEventListener('click', () => pull((i + 1) % cards.length, true));
    });
    deck.addEventListener('keydown', e => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (step && e.target.classList.contains('fq__tab') && !narrow.matches) {
        e.preventDefault();
        pull((order[0] + step + cards.length) % cards.length, true);
      }
    });
    if (narrow.addEventListener) narrow.addEventListener('change', layout);
    if (window.ResizeObserver) {
      const ro = new ResizeObserver(entries => entries.forEach(en => {
        const k = cards.indexOf(en.target.parentElement);
        if (k >= 0) draws[k]();
      }));
      cards.forEach(c => ro.observe(c.querySelector('.fq__card')));
    }
    paint();
    layout();
    return layout;
  })();

  /* ---------- rodapé: contorno em SVG e newsletter ---------- */
  const drawFoot = (() => {
    const shape = document.querySelector('.foot__shape');
    const edge = shape && shape.querySelector('.foot__edge');
    if (!edge) return () => {};
    function draw() {
      const W = shape.offsetWidth, H = shape.offsetHeight;
      if (!W || !H) return;
      const small = W < 600;
      const r = small ? 22 : 38, dip = small ? 16 : 24, run = small ? 26 : 42;
      const a = W * (small ? .2 : .29), b = W - a;
      const f = n => n.toFixed(1);
      const d = `M0 ${r}A${r} ${r} 0 0 1 ${r} 0H${f(a)}C${f(a + .55 * run)} 0 ${f(a + .45 * run)} ${dip} ${f(a + run)} ${dip}H${f(b - run)}C${f(b - .45 * run)} ${dip} ${f(b - .55 * run)} 0 ${f(b)} 0H${W - r}A${r} ${r} 0 0 1 ${W} ${r}V${H - r}A${r} ${r} 0 0 1 ${W - r} ${H}H${r}A${r} ${r} 0 0 1 0 ${H - r}Z`;
      const lip = `M${f(a + run)} ${dip}H${f(b - run)}`;
      edge.setAttribute('viewBox', `0 0 ${W} ${H}`);
      edge.innerHTML = `<defs><linearGradient id="footFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".03"/><stop offset=".35" stop-color="#fff" stop-opacity=".008"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="footLip" gradientUnits="userSpaceOnUse" x1="${f(a + run)}" x2="${f(b - run)}" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><path class="fe-edge" d="${d}"/><path class="fe-glow" d="${lip}"/><path class="fe-lip" d="${lip}"/>`;
    }
    if (window.ResizeObserver) new ResizeObserver(draw).observe(shape);
    draw();
    return draw;
  })();
