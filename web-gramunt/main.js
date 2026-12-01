/* Gramunt Abogados: comportamiento de la página. Todo el contenido es visible sin este script. */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- El aire: un campo WebGL lento detrás de la portada y del cierre ---- */
  const air = document.querySelector('.air');
  const toggle = document.querySelector('[data-air-toggle]');
  // En pantallas pequeñas el fondo queda fijo: menos batería, mismo tono.
  if (air && matchMedia('(min-width: 60rem) and (pointer: fine)').matches) {
    const canvas = document.createElement('canvas');
    canvas.setAttribute('aria-hidden', 'true');
    const gl = canvas.getContext('webgl', { antialias: false, alpha: false, preserveDrawingBuffer: true });
    if (gl) {
      air.prepend(canvas);
      // Los colores salen de los tokens CSS: se pinta cada uno en un píxel y se lee de vuelta en RGB.
      const probe = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
      const tone = (name) => {
        probe.clearRect(0, 0, 1, 1);
        probe.fillStyle = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
        probe.fillRect(0, 0, 1, 1);
        const d = probe.getImageData(0, 0, 1, 1).data;
        return [d[0] / 255, d[1] / 255, d[2] / 255];
      };
      const vs = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
      const fs = `precision mediump float;
uniform vec2 r;uniform float t;uniform vec2 m;uniform vec3 c0;uniform vec3 c1;uniform vec3 c2;uniform vec3 c3;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x),u.y);}
float fb(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
void main(){vec2 uv=gl_FragCoord.xy/r;vec2 p=uv*vec2(r.x/r.y,1.)*1.6;
float s=t*.018;vec2 q=vec2(fb(p+vec2(0.,-s)),fb(p+vec2(5.2,1.3-s)));
vec2 d=uv-m;float part=exp(-dot(d,d)*18.)*.35;
float v=fb(p+2.2*q+vec2(0.,-s*1.6)+part);
vec3 col=mix(lin(c0),lin(c1),smoothstep(.25,.75,v));
col=mix(col,lin(c2),smoothstep(.55,.95,v)*.55);
col=mix(col,lin(c3),.35*smoothstep(.3,1.,q.y)*(1.-uv.y));
gl_FragColor=vec4(pow(col,vec3(1./2.2)),1.);}`;
      const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) console.warn('[air]', gl.getShaderInfoLog(s)); return s; };
      const prog = gl.createProgram();
      gl.attachShader(prog, sh(gl.VERTEX_SHADER, vs));
      gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, fs));
      gl.linkProgram(prog);
      if (gl.getProgramParameter(prog, gl.LINK_STATUS)) {
        gl.useProgram(prog);
        const buf = gl.createBuffer();
        gl.bindBuffer(gl.ARRAY_BUFFER, buf);
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
        const loc = gl.getAttribLocation(prog, 'p');
        gl.enableVertexAttribArray(loc);
        gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
        const u = (k) => gl.getUniformLocation(prog, k);
        gl.uniform3fv(u('c0'), tone('--color-paper'));
        gl.uniform3fv(u('c1'), tone('--air-1'));
        gl.uniform3fv(u('c2'), tone('--air-2'));
        gl.uniform3fv(u('c3'), tone('--air-3'));
        const mouse = { x: 0.5, y: 0.5, tx: 0.5, ty: 0.5 };
        const size = () => {
          const k = 0.5; // medio tamaño: el campo es suave y así cuesta poco
          canvas.width = Math.max(1, Math.round(innerWidth * k));
          canvas.height = Math.max(1, Math.round(innerHeight * k));
          gl.viewport(0, 0, canvas.width, canvas.height);
          gl.uniform2f(u('r'), canvas.width, canvas.height);
        };
        size();
        addEventListener('resize', size, { passive: true });
        addEventListener('pointermove', (e) => { mouse.tx = e.clientX / innerWidth; mouse.ty = 1 - e.clientY / innerHeight; }, { passive: true });
        let t = 40, last = 0, raf = 0;
        const state = { seen: true, held: reduce, hidden: false };
        const frame = (now) => {
          raf = 0;
          const dt = last ? Math.min(now - last, 64) : 16;
          last = now;
          t += dt / 1000;
          mouse.x += (mouse.tx - mouse.x) * 0.04;
          mouse.y += (mouse.ty - mouse.y) * 0.04;
          gl.uniform1f(u('t'), t);
          gl.uniform2f(u('m'), mouse.x, mouse.y);
          gl.drawArrays(gl.TRIANGLES, 0, 3);
          if (running()) raf = requestAnimationFrame(frame);
        };
        const running = () => state.seen && !state.held && !state.hidden;
        const sync = () => {
          if (toggle) toggle.textContent = state.held ? 'Mover el fondo' : 'Detener el fondo';
          if (running() && !raf) { last = 0; raf = requestAnimationFrame(frame); }
        };
        // Un fotograma fijo siempre, aunque el movimiento esté reducido.
        gl.uniform1f(u('t'), t); gl.uniform2f(u('m'), 0.5, 0.5); gl.drawArrays(gl.TRIANGLES, 0, 3);
        // Seguridad: si el campo sale oscuro (GPU sin soporte) o se pierde el contexto, queda el fondo fijo de papel.
        const sane = () => {
          const px = new Uint8Array(4);
          gl.readPixels(canvas.width >> 1, canvas.height >> 1, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
          return px[0] + px[1] + px[2] > 540;
        };
        const retire = () => { state.held = true; canvas.remove(); air.classList.remove('is-live'); if (toggle) toggle.hidden = true; };
        canvas.addEventListener('webglcontextlost', retire);
        if (sane()) air.classList.add('is-live'); else retire();
        setTimeout(() => { if (canvas.isConnected && !sane()) retire(); }, 1500);
        // Sólo se mueve mientras una zona abierta al aire está en pantalla.
        const zones = document.querySelectorAll('[data-air]');
        const visible = new Set();
        const io = new IntersectionObserver((es) => {
          es.forEach((e) => (e.isIntersecting ? visible.add(e.target) : visible.delete(e.target)));
          state.seen = visible.size > 0;
          sync();
        });
        zones.forEach((z) => io.observe(z));
        document.addEventListener('visibilitychange', () => { state.hidden = document.hidden; sync(); });
        if (toggle) toggle.addEventListener('click', () => { state.held = !state.held; sync(); });
        sync();
      }
    }
  }

  /* ---- Áreas: pestañas accesibles con flechas ---- */
  document.querySelectorAll('[data-switch]').forEach((root) => {
    const tabs = [...root.querySelectorAll('[role="tab"]')];
    const select = (tab, focus) => {
      tabs.forEach((t) => {
        const on = t === tab;
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) tab.focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => select(t, false));
      t.addEventListener('keydown', (e) => {
        const k = e.key;
        let j = -1;
        if (k === 'ArrowDown' || k === 'ArrowRight') j = (i + 1) % tabs.length;
        if (k === 'ArrowUp' || k === 'ArrowLeft') j = (i - 1 + tabs.length) % tabs.length;
        if (k === 'Home') j = 0;
        if (k === 'End') j = tabs.length - 1;
        if (j > -1) { e.preventDefault(); select(tabs[j], true); }
      });
    });
    // Un enlace con #area-... abre su pestaña.
    const fromHash = () => { const t = tabs.find((x) => '#' + x.getAttribute('aria-controls') === location.hash); if (t) select(t, false); };
    addEventListener('hashchange', fromHash);
    fromHash();
    if (!tabs.some((t) => t.getAttribute('aria-selected') === 'true')) select(tabs[0], false);
    else select(tabs.find((t) => t.getAttribute('aria-selected') === 'true'), false);
  });

  /* ---- Una sola aparición al entrar en pantalla ---- */
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
    document.querySelectorAll('[data-reveal]').forEach((el) => io.observe(el));
  } else {
    document.querySelectorAll('[data-reveal]').forEach((el) => el.classList.add('is-in'));
  }

  /* ---- Formulario de consulta: sin destino conectado todavía ---- */
  document.querySelectorAll('form[data-endpoint]').forEach((form) => {
    const help = form.querySelector('[aria-live]');
    const btn = form.querySelector('button[type="submit"]');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const fields = [...form.querySelectorAll('input, select, textarea')];
      fields.forEach((f) => { f.removeAttribute('aria-invalid'); f.removeAttribute('aria-describedby'); });
      const bad = fields.find((f) => !f.checkValidity());
      if (bad) {
        bad.setAttribute('aria-invalid', 'true');
        bad.setAttribute('aria-describedby', help.id);
        help.textContent = bad.type === 'email'
          ? 'El correo parece incompleto. Escríbalo como nombre@ejemplo.com.'
          : bad.type === 'checkbox'
            ? 'Para responderle necesitamos que acepte la política de privacidad.'
            : 'Falta este dato para poder responderle.';
        bad.focus();
        return;
      }
      if (!form.dataset.endpoint) { help.textContent = 'No se ha enviado nada: el formulario aún no está conectado. Llámenos al 93 317 14 00.'; return; }
      btn.setAttribute('aria-busy', 'true');
      fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form) })
        .then((r) => { help.textContent = r.ok ? 'Recibido. Le responderemos en el correo que nos ha indicado.' : 'No se ha podido enviar. Inténtelo de nuevo en un minuto o llámenos.'; if (r.ok) form.reset(); })
        .catch(() => { help.textContent = 'No se ha podido enviar. Inténtelo de nuevo en un minuto o llámenos.'; })
        .finally(() => btn.removeAttribute('aria-busy'));
    });
  });
})();
