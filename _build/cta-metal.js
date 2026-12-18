
// CTA de metal líquido: um shader WebGL desenha o anel de metal no <canvas>.
// Sem WebGL, o botão fica com a borda cromada estática do CSS (.chrome-cta::before).
document.querySelectorAll('[data-chrome]').forEach(cta => {
  const canvas = cta.querySelector('.chrome-cta__metal');
  const face = cta.querySelector('.chrome-cta__face');
  let gl;
  try {
    gl = canvas.getContext('webgl', { alpha: true, antialias: false, premultipliedAlpha: false, powerPreference: 'low-power' });
  } catch (e) {}
  if (!gl) return;

  const VERT = 'attribute vec2 a_position;void main(){gl_Position=vec4(a_position,0.,1.);}';
  const FRAG = `precision highp float;
uniform vec2 u_res, u_half, u_pointer;
uniform float u_time, u_hover, u_k;
float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float sdRound(vec2 p, vec2 b, float r){ vec2 q = abs(p) - b + r; return min(max(q.x, q.y), 0.) + length(max(q, 0.)) - r; }
vec3 brass(float x){ return mix(vec3(.79, .63, .15), vec3(1., .92, .70), .5 + .5 * cos(6.28318 * x)); }
void main(){
  vec2 q = (gl_FragCoord.xy - .5 * u_res) / u_k;
  float aa = 1. / u_k, t = u_time;
  float d = sdRound(q, u_half + vec2(6., 4.), u_half.y + 4.);   // pílula um pouco maior que o botão
  float mask = 1. - smoothstep(-aa, aa, d);
  float inside = smoothstep(-10. - aa, -8. + aa, d);             // desenha só um anel de ~10px
  float a = atan(q.y / (u_half.y + 2.), q.x / (u_half.x + 2.));  // ângulo em volta do botão
  float spin = a + t * (.40 + u_hover * .3) + (u_pointer.x - .5) * 2.4 + u_hover * .4; // hover acelera o giro
  float wide = .5 + .5 * sin(a * 2. - .4);
  float flag = pow(max(0., sin(spin * 2. + .2)), 8.);
  float strip = pow(max(0., cos(spin * 3. - 1.)), 38.);          // faixas de reflexo que circulam
  float rim = exp(-pow((d + 1.6) / .9, 2.));
  float grain = (hash(floor(vec2(q.x * .7, q.y * 4.))) - .5) * .024;
  vec3 metal = vec3(.030, .030, .034) + vec3(.21, .21, .22) * wide + vec3(.40, .39, .37) * strip;
  metal *= 1. - flag * .75;
  metal += rim * vec3(.55, .54, .51);
  float spectral = pow(max(0., cos(spin * 3. - 1.)), 22.);
  vec3 col = metal + brass(a * .5 + t * .11) * spectral * .42 + grain; // reflexo tingido de brass
  gl_FragColor = vec4(col, clamp(mask * inside, 0., 1.));
}`;

  const compile = (type, src) => {
    const s = gl.createShader(type);
    gl.shaderSource(s, src);
    gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  };
  let prog;
  try {
    prog = gl.createProgram();
    gl.attachShader(prog, compile(gl.VERTEX_SHADER, VERT));
    gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, FRAG));
    gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog));
  } catch (e) {
    console.warn('Chrome CTA fallback:', e.message);
    return;
  }
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1]), gl.STATIC_DRAW);
  const pos = gl.getAttribLocation(prog, 'a_position');
  gl.enableVertexAttribArray(pos);
  gl.vertexAttribPointer(pos, 2, gl.FLOAT, false, 0, 0);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  const U = {};
  ['res', 'half', 'pointer', 'time', 'hover', 'k'].forEach(n => { U[n] = gl.getUniformLocation(prog, 'u_' + n); });
  cta.classList.add('is-gl');

  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const st = { x: .5, hover: 0, eased: 0, seen: true, t: 0, last: 0, raf: 0 };
  let k = 1, half = [0, 0];

  function draw() {
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniform2f(U.res, canvas.width, canvas.height);
    gl.uniform2f(U.half, half[0], half[1]);
    gl.uniform2f(U.pointer, st.x, .5);
    gl.uniform1f(U.time, st.t);
    gl.uniform1f(U.hover, st.eased);
    gl.uniform1f(U.k, k);
    gl.drawArrays(gl.TRIANGLES, 0, 6);
  }
  function resize() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const r = canvas.getBoundingClientRect(), f = face.getBoundingClientRect();
    canvas.width = Math.max(1, Math.round(r.width * dpr));
    canvas.height = Math.max(1, Math.round(r.height * dpr));
    k = f.height * dpr / 166;
    half = [f.width * dpr / 2 / k, 83];
    gl.viewport(0, 0, canvas.width, canvas.height);
    draw();
  }
  function frame(now) {
    st.raf = 0;
    const dt = st.last ? Math.min(.05, (now - st.last) / 1000) : 0;
    st.last = now;
    if (!reduce.matches) st.t += dt;
    st.eased += .13 * (st.hover - st.eased);  // entrada e saída suaves do hover
    draw();
    if (st.seen && (!reduce.matches || Math.abs(st.hover - st.eased) > .002)) loop();
  }
  function loop() { if (!st.raf) st.raf = requestAnimationFrame(frame); }
  function stop() { if (st.raf) cancelAnimationFrame(st.raf); st.raf = 0; st.last = 0; }

  cta.addEventListener('pointermove', e => {
    const r = canvas.getBoundingClientRect();
    st.x = (e.clientX - r.left) / r.width;
    const f = face.getBoundingClientRect();
    face.style.setProperty('--px', ((e.clientX - f.left) / f.width * 100).toFixed(1) + '%');
    if (reduce.matches) loop();
  });
  const setHover = v => () => { st.hover = v; loop(); };
  cta.addEventListener('pointerenter', setHover(1));
  cta.addEventListener('pointerleave', setHover(0));
  cta.addEventListener('focus', setHover(1));
  cta.addEventListener('blur', setHover(0));
  // só anima enquanto o botão está na tela
  new IntersectionObserver(([en]) => { st.seen = en.isIntersecting; st.seen ? loop() : stop(); }, { rootMargin: '80px' }).observe(cta);
  if (window.ResizeObserver) new ResizeObserver(resize).observe(face);
  if (document.fonts) document.fonts.ready.then(resize);
  resize();
  loop();
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); stop(); cta.classList.remove('is-gl'); });
});
