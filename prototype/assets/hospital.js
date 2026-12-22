// ภาพถ่ายโรงพยาบาลแบบมีมิติ: เลื่อนพิกเซลตามความลึก หมอกลอย และแสงยามเย็น ถ้าเครื่องไม่มี WebGL จะเห็นภาพนิ่งจาก CSS แทน
(() => {
  const stage = document.querySelector('.jl-stage');
  if (!stage) return;
  const canvas = document.createElement('canvas');
  canvas.setAttribute('aria-hidden', 'true');
  const gl = canvas.getContext('webgl', { alpha: true, premultipliedAlpha: true });
  if (!gl) return;

  const VERTEX = 'attribute vec2 p; varying vec2 v; void main(){ v = p * .5 + .5; gl_Position = vec4(p, 0., 1.); }';
  const FRAGMENT = `precision highp float;
    varying vec2 v; uniform sampler2D photo, depth; uniform vec2 view, shift; uniform float time, dusk;
    float hash(vec2 p){ return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
    float noise(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f);
      return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
    float fbm(vec2 p){ return noise(p) * .55 + noise(p * 2.1 + 7.) * .3 + noise(p * 4.3 + 19.) * .15; }
    void main(){
      vec2 uv = vec2(v.x, 1. - v.y);
      uv = uv * view + (1. - view) * vec2(.4, .4);
      uv = (uv - vec2(.55, .42)) * .96 + vec2(.55, .42);
      // เดินตามแนวสายตาจากใกล้ไปไกล จนเจอผิวที่อยู่ในตำแหน่งนั้นจริง
      vec2 at = uv; float layer = 1., last = 0., before = 0.;
      for (int i = 0; i < 28; i++) {
        at = uv - shift * (layer - .45);
        float d = texture2D(depth, at).r;
        if (d >= layer) { float a = d - layer, b = before - last; at = mix(at, uv - shift * (last - .45), clamp(a / (a - b + 1e-4), 0., 1.)); break; }
        last = layer; before = d; layer -= 1. / 28.;
      }
      vec4 c = texture2D(photo, at); vec3 info = texture2D(depth, at).rgb;
      vec3 col = c.a > 0. ? c.rgb : vec3(1.);
      float far = 1. - info.r;
      vec3 night = pow(col, vec3(1.25)) * mix(vec3(.40, .42, .68), vec3(.78, .55, .56), smoothstep(.75, 1., far) * .8);
      night = mix(night, vec3(.98, .66, .47), smoothstep(.13, .0, at.y) * .75);
      night += vec3(1., .69, .33) * (info.g * 1.05 + info.b * .5);
      col = mix(col, night, dusk);
      float band = smoothstep(.36, .12, at.y) * smoothstep(-.02, .07, at.y) * smoothstep(.72, .98, far);
      float mist = smoothstep(.38, .8, fbm(vec2(at.x * 3.2 - time * .022, at.y * 11. + time * .008))) * band;
      col = mix(col, mix(vec3(.95, .97, .98), vec3(.93, .72, .66), dusk), mist * .62);
      float alpha = 1.;
      gl_FragColor = vec4(col * alpha, alpha);
    }`;
  const compile = (type, source) => {
    const s = gl.createShader(type); gl.shaderSource(s, source); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  };
  const program = gl.createProgram();
  gl.attachShader(program, compile(gl.VERTEX_SHADER, VERTEX)); gl.attachShader(program, compile(gl.FRAGMENT_SHADER, FRAGMENT));
  gl.linkProgram(program); gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.bindAttribLocation(program, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(program, 'p'), 2, gl.FLOAT, false, 0, 0);
  const u = Object.fromEntries(['photo', 'depth', 'view', 'shift', 'time', 'dusk'].map((n) => [n, gl.getUniformLocation(program, n)]));

  const PHOTO_RATIO = 1500 / 806, REACH = { x: 0.036, y: 0.018 };
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let goal = { x: 0, y: 0 }, now = { x: 0, y: 0 }, dusk = 0, duskGoal = 0, clock = 0, last = 0, frame = 0, visible = true, idleAt = 0;

  function tick(t) {
    frame = 0;
    const dt = Math.min((t - last) / 1000, 0.05); last = t;
    if (!calm.matches) {
      clock += dt;
      if (t > idleAt) goal = { x: Math.sin(clock * 0.45) * 0.8, y: Math.cos(clock * 0.32) * 0.5 };   // เคลื่อนช้า ๆ เหมือนโดรนลอยตัว
    }
    const ease = (rate) => (calm.matches ? 1 : 1 - Math.exp(-dt * rate));
    now = { x: now.x + (goal.x - now.x) * ease(3), y: now.y + (goal.y - now.y) * ease(3) };
    dusk += (duskGoal - dusk) * ease(2.2);
    gl.uniform2f(u.shift, now.x * REACH.x, now.y * REACH.y);
    gl.uniform1f(u.time, clock); gl.uniform1f(u.dusk, dusk);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!calm.matches) wake();
  }
  function wake() { if (!frame && visible && !document.hidden) frame = requestAnimationFrame(tick); }
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight, dpr = Math.min(devicePixelRatio, 2);
    if (!w || !h) return;
    canvas.width = w * dpr; canvas.height = h * dpr; gl.viewport(0, 0, canvas.width, canvas.height);
    const ratio = w / h;
    gl.uniform2f(u.view, Math.min(1, ratio / PHOTO_RATIO), Math.min(1, PHOTO_RATIO / ratio));   // เต็มกรอบเหมือน background-size: cover
    wake();
  }
  const look = (x, y) => { goal = { x: Math.max(-1, Math.min(1, x)), y: Math.max(-1, Math.min(1, y)) }; idleAt = performance.now() + 4000; wake(); };

  const load = (src) => new Promise((resolve, reject) => { const i = new Image(); i.onload = () => resolve(i); i.onerror = reject; i.src = src; });
  Promise.all([load(window.JL_PHOTO), load(window.JL_DEPTH)]).then((images) => {
    images.forEach((image, i) => {
      gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, image);
      for (const [k, value] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, value);
      gl.uniform1i(i ? u.depth : u.photo, i);
    });
    stage.prepend(canvas);
    canvas.addEventListener('webglcontextlost', () => { visible = false; canvas.remove(); document.body.classList.remove('jl-3d', 'jl-dusk'); });   // กลับไปใช้ภาพนิ่ง
    new ResizeObserver(resize).observe(stage);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; last = performance.now(); wake(); }).observe(stage);
    document.addEventListener('visibilitychange', () => { last = performance.now(); wake(); });
    calm.addEventListener('change', wake);
    const head = stage.closest('.pkp_structure_head');
    head.addEventListener('pointermove', (e) => {
      if (calm.matches && !e.buttons) return;
      const r = head.getBoundingClientRect();
      look(((e.clientX - r.left) / r.width) * 2 - 1, ((e.clientY - r.top) / r.height) * 2 - 1);
    });
    stage.querySelector('[data-turn="left"]').addEventListener('click', () => look(goal.x - 0.6, goal.y));
    stage.querySelector('[data-turn="right"]').addEventListener('click', () => look(goal.x + 0.6, goal.y));
    const time = stage.querySelector('[data-time]');
    time.addEventListener('click', () => {
      duskGoal = duskGoal ? 0 : 1;
      time.textContent = duskGoal ? 'ดูยามเช้า' : 'ดูยามเย็น';
      document.body.classList.toggle('jl-dusk', !!duskGoal);
      wake();
    });
    resize();
    document.body.classList.add('jl-3d');
  }).catch((error) => console.warn('แสดงภาพแบบมีมิติไม่ได้ ใช้ภาพนิ่งแทน', error));
})();
