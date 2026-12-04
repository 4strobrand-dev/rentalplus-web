// RentalPlus — interacciones básicas
(() => {
  const header = document.querySelector('.header');
  const onScroll = () => header.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Menú móvil
  const burger = document.querySelector('.burger');
  const nav = document.querySelector('.nav');
  burger?.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });

  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Las tarjetas de una misma fila aparecen una detrás de otra
  document.querySelectorAll('.reveal').forEach(el => {
    const hermanos = [...el.parentElement.children].filter(h => h.classList.contains('reveal'));
    const n = hermanos.indexOf(el);
    if (hermanos.length > 1 && n > 0 && !quieto) {
      el.style.transitionDelay = `${Math.min(n, 5) * 90}ms`;
      // al terminar, quitamos el retraso para que el efecto al pasar el ratón sea inmediato
      el.addEventListener('transitionend', () => { el.style.transitionDelay = ''; }, { once: true });
    }
  });

  // Cifras que cuentan desde 0
  const contar = b => {
    const nodo = [...b.childNodes].find(t => t.nodeType === 3 && /^\s*\d+\s*$/.test(t.textContent));
    if (!nodo || quieto || b.dataset.contado) return;
    b.dataset.contado = '1'; // que no se cuente dos veces
    const fin = +nodo.textContent.trim(), t0 = performance.now(), dur = 1400;
    const paso = t => {
      const p = Math.min((t - t0) / dur, 1);
      nodo.textContent = Math.round(fin * (1 - Math.pow(1 - p, 3)));
      if (p < 1) setTimeout(() => paso(performance.now()), 30);
    };
    nodo.textContent = '0'; paso(t0);
    setTimeout(() => { nodo.textContent = fin; }, dur + 200); // por si el navegador pausa la animación
  };

  // Aparición suave al hacer scroll
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in'); io.unobserve(e.target);
    e.target.querySelectorAll('.cifra b').forEach(contar);
  }), { threshold: .12 });
  document.querySelectorAll('.reveal, .pasos-lista, .cifras').forEach(el => io.observe(el));

  // Barra de valoración del inicio → lleva los datos al formulario de contacto
  const valora = document.querySelector('#valora');
  valora?.addEventListener('submit', ev => {
    ev.preventDefault();
    const d = Object.fromEntries(new FormData(valora));
    sessionStorage.setItem('rp-valora', JSON.stringify(d));
    location.href = 'contacto.php#formulario';
  });

  // Formulario de contacto: rellena con la valoración y junta los campos extra en el mensaje
  const form = document.querySelector('#contact');
  if (form) {
    try {
      const d = JSON.parse(sessionStorage.getItem('rp-valora') || 'null');
      if (d) {
        if (d.ciudad) form.ciudad.value = d.ciudad;
        if (d.tipo) form.tipo.value = d.tipo;
        form.asunto.value = 'Quiero una valoración gratuita';
        if (d.renta) form.mensaje.value = `Renta que espero: ${d.renta}.\n`;
        sessionStorage.removeItem('rp-valora');
      }
    } catch (e) {}
    // Si vienen desde el botón de un plan, lo apuntamos en el asunto
    const plan = new URLSearchParams(location.search).get('plan');
    if (plan) form.asunto.value = 'Quiero contratar el Plan ' + (plan === 'premium' ? 'Premium' : 'Estándar');
    form.addEventListener('submit', () => {
      const extra = [
        form.telefono.value && `Teléfono: ${form.telefono.value}`,
        form.ciudad.value && `Ciudad del inmueble: ${form.ciudad.value}`,
        form.tipo.value && `Tipo de inmueble: ${form.tipo.value}`,
      ].filter(Boolean).join('\n');
      if (extra && !form.mensaje.value.includes('Ciudad del inmueble:')) form.mensaje.value += `\n\n${extra}`;
    });
  }

  // Vídeo de YouTube: solo se carga al pulsar
  document.querySelectorAll('[data-yt]').forEach(b => b.addEventListener('click', () => {
    b.outerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.yt}?autoplay=1" title="Vídeo de RentalPlus" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen style="width:100%;aspect-ratio:16/9;border:0;border-radius:28px"></iframe>`;
  }));

  // Asegura que se llega al formulario cuando se viene desde otro botón
  if (location.hash) {
    const ir = () => document.querySelector(location.hash)?.scrollIntoView({ block: 'start', behavior: 'instant' });
    setTimeout(ir, 150); document.fonts?.ready.then(() => setTimeout(ir, 50));
  }

  // Planes: al desplegar uno se despliegan los dos, para compararlos
  const mas = [...document.querySelectorAll('.plan-mas')];
  mas.forEach(d => d.addEventListener('toggle', () => mas.forEach(o => { if (o.open !== d.open) o.open = d.open; })));

  const y = document.querySelector('#anio'); if (y) y.textContent = new Date().getFullYear();
})();
