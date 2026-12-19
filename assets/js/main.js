/* Trinity Rent A Car — shared behaviour */
(function () {
  'use strict';
  var d = document, body = d.body, WA = body.getAttribute('data-wa') || '';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* header + progress + parallax */
  var hdr = $('.hdr'), bar = $('.progress'), bg = $('.hero-bg'), ticking = false;
  function onScroll() {
    var y = window.scrollY || 0, max = d.documentElement.scrollHeight - window.innerHeight;
    if (hdr) hdr.classList.toggle('scrolled', y > 24);
    if (bar) bar.style.setProperty('--p', max > 0 ? Math.min(1, y / max) : 0);
    if (bg && !reduce && y < window.innerHeight * 1.2) bg.style.setProperty('--py', (y * 0.18) + 'px');
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* mobile nav */
  var burger = $('.burger'), nav = $('#nav');
  function setNav(open) {
    body.classList.toggle('nav-open', open);
    if (burger) { burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu'); }
  }
  if (burger) burger.addEventListener('click', function () { setNav(!body.classList.contains('nav-open')); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') { setNav(false); $$('.nav>li.open').forEach(function (l) { l.classList.remove('open'); }); } });
  window.addEventListener('resize', function () { if (window.innerWidth > 1080) setNav(false); });
  $$('.dd-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var li = b.parentNode, o = !li.classList.contains('open');
      li.classList.toggle('open', o); b.setAttribute('aria-expanded', o);
    });
  });
  if (nav) $$('a', nav).forEach(function (a) { a.addEventListener('click', function () { setNav(false); }); });

  /* reveal on scroll (with stagger) */
  $$('[data-stagger]').forEach(function (p) {
    $$('.rv', p).forEach(function (el, i) { el.style.setProperty('--d', Math.min(i, 8) * 0.08 + 's'); });
  });
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('in'); io.unobserve(e.target);
      if (e.target.hasAttribute('data-count')) count(e.target);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' }) : null;
  $$('.rv,[data-count]').forEach(function (el) { io ? io.observe(el) : el.classList.add('in'); });

  function count(el) {
    var end = parseFloat(el.getAttribute('data-count')), suf = el.getAttribute('data-suffix') || '', t0 = null, dur = 1600;
    if (reduce) { el.textContent = end + suf; return; }
    function f(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = Math.round(end * e) + suf;
      if (p < 1) requestAnimationFrame(f);
    }
    requestAnimationFrame(f);
  }

  /* fleet filter */
  var tabs = $$('.tab[data-filter]');
  tabs.forEach(function (t) {
    t.addEventListener('click', function () {
      var f = t.getAttribute('data-filter');
      tabs.forEach(function (x) { x.setAttribute('aria-pressed', x === t); });
      $$('[data-cat]').forEach(function (c) {
        var show = f === 'all' || c.getAttribute('data-cat') === f;
        if (show) { c.hidden = false; requestAnimationFrame(function () { c.classList.remove('gone'); }); }
        else { c.classList.add('gone'); setTimeout(function () { if (c.classList.contains('gone')) c.hidden = true; }, 350); }
      });
    });
  });

  /* WhatsApp forms */
  $$('form[data-wa]').forEach(function (form) {
    var msg = $('.form-msg', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var lines = [form.getAttribute('data-wa') || 'Hello Trinity Rent A Car, I would like a quote.'];
      $$('input,select,textarea', form).forEach(function (el) {
        var v = (el.value || '').trim();
        if (!v || !el.name) return;
        lines.push((el.getAttribute('data-label') || el.name) + ': ' + v);
      });
      var url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(lines.join('\n'));
      if (msg) msg.textContent = 'Opening WhatsApp…';
      var w = window.open(url, '_blank', 'noopener');
      if (!w) window.location.href = url;
    });
  });

  /* page transitions */
  $$('a[href]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var h = a.getAttribute('href');
      if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target || a.hasAttribute('download')) return;
      if (!h || h.charAt(0) === '#' || /^(https?:|mailto:|tel:|\/\/)/i.test(h)) return;
      if (a.pathname === location.pathname && a.hash) return;
      if (reduce) return;
      e.preventDefault(); body.classList.add('leaving');
      setTimeout(function () { location.href = a.href; }, 220);
    });
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) body.classList.remove('leaving'); });
})();
