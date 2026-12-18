// Portfólio Lucas Sousa. Masthead, menu, FAQ, rodapé, colmeia e hub.
(() => {
  /* ---------- CONFIGURAÇÃO: WhatsApp ---------- */
  const WHATSAPP = '5598987205917';   // vem de WHATSAPP no build_site.py
  document.querySelectorAll('[data-wa]').forEach(a => {
    a.href = 'https://wa.me/' + WHATSAPP + (a.dataset.wa ? '?text=' + encodeURIComponent(a.dataset.wa) : '');
    a.target = '_blank';
    a.rel = 'noopener';
  });

  const $ = id => document.getElementById(id);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const yr = $('year'); if (yr) yr.textContent = new Date().getFullYear();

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


  /* ---------- colmeia: física dos hexágonos ---------- */
  (()=>{const e=document.getElementById("hive");if(!e||reduce)return;const o=matchMedia("(hover: hover) and (pointer: fine)").matches,n=e.querySelector(".hive__stage"),r=[...e.querySelectorAll(".hex")],a=(()=>{let e=7;return()=>(e=16807*e%2147483647)/2147483647})(),s=r.map(e=>({el:e,d:+e.dataset.d||1,x:0,y:0,vx:0,vy:0,s:1,vs:0,bx:0,by:0,jx:0,jy:0,gx:0,gy:0,f:[.5+.5*a(),.8+.6*a(),.45+.5*a(),.9+.6*a(),.3+.3*a()],ph:[0,0,0,0,0].map(()=>6.3*a())}));let i=!1,l=0,c=null,d=null,u=0,p=0,h=0,f=0;const m=e=>{const t=n.getBoundingClientRect(),o=e.el.getBoundingClientRect();e.bx=o.left-t.left+o.width/2-e.x,e.by=o.top-t.top+o.height/2-e.y},g=e=>{const t=n.getBoundingClientRect();u=e.clientX-t.left,p=e.clientY-t.top},y=e=>{const t=a()*Math.PI*2,o=16+18*a();e.jx=Math.cos(t)*o,e.jy=Math.sin(t)*o};function v(e){const t=Math.min(.05,(e-(f||e))/1e3)||.016;f=e;const n=e/1e3;l+=.06*((i&&o?1:0)-l);const r=s[0].el.offsetWidth,a=1.9*r,g=d||c;g&&m(g),c&&!d&&o&&Math.hypot(u-(c.bx+c.x),p-(c.by+c.y))>.62*r&&(c=null);let y=l>.002;for(const e of s){let r=l*(6+4*e.d)*(Math.sin(n*e.f[0]+e.ph[0])+.5*Math.sin(n*e.f[1]+e.ph[1])),s=l*(6+4*e.d)*(Math.sin(n*e.f[2]+e.ph[2])+.5*Math.sin(n*e.f[3]+e.ph[3])),i=1,h=110,f=13;if(e===d)r=u-e.bx-e.gx,s=p-e.by-e.gy,i=1.1,h=260,f=22;else if(e===c)r=e.jx+(o?.22*(u-e.bx):0),s=e.jy+(o?.22*(p-e.by):0),i=1.07;else if(g){const t=e.bx-(g.bx+g.x),o=e.by-(g.by+g.y),n=Math.hypot(t,o)||1,i=(d?26:18)*Math.exp(-n/a);r+=t/n*i,s+=o/n*i}e.vx+=((r-e.x)*h-e.vx*f)*t,e.x+=e.vx*t,e.vy+=((s-e.y)*h-e.vy*f)*t,e.y+=e.vy*t,e.vs+=(140*(i-e.s)-15*e.vs)*t,e.s+=e.vs*t,e.el.style.setProperty("--mx",e.x.toFixed(2)+"px"),e.el.style.setProperty("--my",e.y.toFixed(2)+"px"),e.el.style.setProperty("--s",e.s.toFixed(4)),e.el.style.setProperty("--rz",(2*l*Math.sin(n*e.f[4]+e.ph[4])+(e===c?.12*e.jx:0)+(e===d?.006*e.vx:0)).toFixed(3)+"deg"),(Math.abs(e.vx)+Math.abs(e.vy)+40*Math.abs(e.vs)>.02||Math.abs(e.x)+Math.abs(e.y)>.05)&&(y=!0)}h=y||c||d?requestAnimationFrame(v):(f=0,0)}const w=()=>{h||(h=requestAnimationFrame(v))},x=()=>s.forEach(m);n.addEventListener("pointerenter",e=>{g(e),i=!0,w()}),n.addEventListener("pointermove",e=>{g(e),i||(i=!0,w())}),n.addEventListener("pointerleave",()=>{d||(i=!1,c=null,w())}),s.forEach(t=>{t.el.addEventListener("pointerenter",e=>{o&&!d&&c!==t&&(g(e),x(),y(t),c=t,i=!0,w())}),t.el.addEventListener("pointerdown",o=>{if(g(o),x(),"touch"===o.pointerType)return y(t),c=t,w(),clearTimeout(t.timer),void(t.timer=setTimeout(()=>{c===t&&(c=null,w())},900));o.preventDefault(),d=t,t.gx=u-(t.bx+t.x),t.gy=p-(t.by+t.y),t.el.setPointerCapture(o.pointerId),e.classList.add("is-grabbing"),w()}),t.el.addEventListener("pointermove",e=>{d===t&&g(e)});const n=()=>{d===t&&(d=null,c=null,e.classList.remove("is-grabbing"),w())};t.el.addEventListener("pointerup",n),t.el.addEventListener("pointercancel",n)})})();
  /* névoa da colmeia só anima com a seção na tela */
  (() => {
    const h = $('hive');
    if (!h || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(([en]) => h.classList.toggle('is-live', en.isIntersecting)).observe(h);
  })();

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

  /* ---------- medidas: carga, fontes e redimensionamento ---------- */
  const remeasure = () => { mastMorph.measure(); drawMast(); layoutFaq(); drawFoot(); hub.measure(); };
  remeasure();
  let resizeT;
  addEventListener('resize', () => { clearTimeout(resizeT); resizeT = setTimeout(remeasure, 160); });
  addEventListener('load', remeasure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);

  /* ---------- hero: lâmpada e "ls" aceso seguem o ponteiro ---------- */
  const hero = document.querySelector('.hero'), brand = $('heroBrand');
  if (hero && brand && !reduce && matchMedia('(hover: hover)').matches) {
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect(), b = brand.getBoundingClientRect();
      hero.style.setProperty('--lx', (e.clientX - r.left) + 'px');
      hero.style.setProperty('--ly', (e.clientY - r.top) + 'px');
      brand.style.setProperty('--bx', (e.clientX - b.left) + 'px');
      brand.style.setProperty('--by', (e.clientY - b.top) + 'px');
      hero.classList.add('is-lit');
    });
    hero.addEventListener('pointerleave', () => hero.classList.remove('is-lit'));
  }

  /* ---------- entrada dos blocos ao rolar ---------- */
  const rv = document.querySelectorAll('.rv');
  if (reduce || !('IntersectionObserver' in window)) rv.forEach(el => el.classList.add('is-in'));
  else {
    const io2 = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io2.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io2.observe(el));
  }
})();
