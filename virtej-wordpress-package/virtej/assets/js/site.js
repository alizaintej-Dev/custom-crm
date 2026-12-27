(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* loading splash: once per visit, plays while the page loads, never longer than a few seconds */
  (function () {
    var sp = $('.splash'); if (!sp) return;
    var root = document.documentElement, reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (root.classList.contains('no-splash') || reduced) { sp.classList.add('gone'); return; }
    var bar = $('.sp-bar i', sp), num = $('.sp-count b', sp), t0 = Date.now(), MIN = 2300, loaded = document.readyState === 'complete', over = false, p = 0;
    root.classList.add('splashing');
    window.addEventListener('load', function () { loaded = true; });
    function finish() {
      if (over) return; over = true;
      bar.style.setProperty('--p', 1); num.textContent = '100';
      try { sessionStorage.setItem('vt-splash', '1'); } catch (e) {} try { if (!window.name) window.name = 'vt-splash'; } catch (e) {}
      setTimeout(function () { sp.classList.add('done'); }, 250);
      setTimeout(function () { sp.classList.add('gone'); root.classList.remove('splashing'); }, 1700);
    }
    (function tick() {
      if (over) return;
      var t = Date.now() - t0, target = loaded ? 1 : Math.min(.9, t / MIN * .9);
      p += (Math.min(target, t / MIN) - p) * .12;
      bar.style.setProperty('--p', p.toFixed(3)); num.textContent = Math.round(p * 100);
      if ((loaded && t >= MIN) || t > 6000) finish(); else requestAnimationFrame(tick);
    })();
  })();

  /* nav */
  var nav = $('#mainnav'), tgl = $('.navtoggle');
  if (tgl && nav) tgl.addEventListener('click', function () { tgl.setAttribute('aria-expanded', nav.classList.toggle('open')); });
  $$('.has-sub > button').forEach(function (b) {
    b.addEventListener('click', function () { b.setAttribute('aria-expanded', b.parentElement.classList.toggle('open')); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') $$('.has-sub.open').forEach(function (l) { l.classList.remove('open'); });
  });

  /* team builder */
  var bd = $('#builder');
  if (bd) {
    var MODES = {
      augment: { label: 'team', note: 'They join your tools and stand-ups. You set the priorities, we handle recruiting and payroll.', roles: ['Front-end', 'Back-end', 'Full stack', 'Mobile', 'QA', 'DevOps', 'AI and data', 'Project manager'], start: { 'Back-end': 1, 'Front-end': 1 } },
      white: { label: 'team', note: 'We build under your brand. Your client talks to you, never to us.', roles: ['Web design', 'Front-end', 'Back-end', 'WordPress', 'Mobile', 'QA', 'Project manager'], start: { 'WordPress': 1, 'Web design': 1 } },
      product: { label: 'team', note: 'We scope it, price it and build it, then stay on to support it.', roles: ['Product design', 'Web app', 'Mobile app', 'Back-end', 'QA', 'Project manager'], start: { 'Product design': 1, 'Web app': 1, 'Back-end': 1 } }
    };
    var mode = 'augment', sel = {}, chips = $('[data-chips]', bd), seats = $('[data-seats]', bd), sum = $('[data-sum]', bd), go = $('[data-go]', bd), note = $('[data-note]', bd);
    function total() { return Object.keys(sel).reduce(function (a, k) { return a + sel[k]; }, 0); }
    function renderChips() {
      chips.innerHTML = '';
      MODES[mode].roles.forEach(function (r) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'chip'; b.textContent = r;
        b.setAttribute('aria-pressed', sel[r] ? 'true' : 'false');
        b.addEventListener('click', function () { if (sel[r]) delete sel[r]; else sel[r] = 1; renderChips(); renderSeats(); });
        chips.appendChild(b);
      });
    }
    function renderSeats() {
      seats.innerHTML = '';
      var keys = MODES[mode].roles.filter(function (r) { return sel[r]; });
      keys.forEach(function (r) {
        var li = document.createElement('li'); li.className = 'pick';
        li.innerHTML = '<span class="n">' + sel[r] + '</span><span>' + r + '</span><button type="button" aria-label="One less ' + r + '">&minus;</button><button type="button" aria-label="One more ' + r + '">+</button>';
        var bt = li.querySelectorAll('button');
        bt[0].addEventListener('click', function () { sel[r]--; if (!sel[r]) delete sel[r]; renderChips(); renderSeats(); });
        bt[1].addEventListener('click', function () { if (sel[r] < 9) sel[r]++; renderSeats(); });
        seats.appendChild(li);
      });
      var n = total();
      sum.className = 'team-sum' + (n ? '' : ' empty');
      sum.textContent = n ? n + (n === 1 ? ' person' : ' people') + ' on your ' + MODES[mode].label + '. We confirm the exact mix on a free call.' : 'Pick the roles you need above.';
      var q = keys.map(function (r) { return sel[r] + ' ' + r; }).join(', ');
      go.href = '/contact/?need=' + encodeURIComponent(({ augment: 'Add engineers', white: 'White-label work for my clients', product: 'Build software' })[mode] + (q ? ': ' + q : ''));
    }
    function setMode(m) {
      mode = m; sel = {}; var s = MODES[m].start; Object.keys(s).forEach(function (k) { sel[k] = s[k]; });
      $$('[data-mode]', bd).forEach(function (t) { t.setAttribute('aria-selected', t.dataset.mode === m ? 'true' : 'false'); });
      note.textContent = MODES[m].note; renderChips(); renderSeats();
    }
    $$('[data-mode]', bd).forEach(function (t) { t.addEventListener('click', function () { setMode(t.dataset.mode); }); });
    setMode('augment');
  }


  /* on-page navigation highlights the section you are reading */
  var navLinks = $$('.doc-nav a, .ar-toc a');
  if (navLinks.length && 'IntersectionObserver' in window) {
    var map = {}; navLinks.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var spy = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && map[e.target.id]) { navLinks.forEach(function (x) { x.classList.remove('on'); }); map[e.target.id].classList.add('on'); map[e.target.id].scrollIntoView({ block: 'nearest', inline: 'center' }); } });
    }, { rootMargin: '-35% 0px -55% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) spy.observe(s); });
  }

  /* faq accordion */
  $$('[data-acc] > li').forEach(function (li, _, all) {
    $('button', li).addEventListener('click', function () {
      var was = li.classList.contains('open');
      all.forEach(function (x) { x.classList.remove('open'); $('button', x).setAttribute('aria-expanded', 'false'); });
      if (!was) { li.classList.add('open'); $('button', li).setAttribute('aria-expanded', 'true'); }
    });
  });

  /* photo slots: show a soft placeholder if a photo file is missing */
  $$('.ph img').forEach(function (img) {
    var miss = function () { img.parentNode.classList.add('missing'); };
    if (img.complete && !img.naturalWidth) miss(); else img.addEventListener('error', miss);
  });

  /* systems tabs */
  $$('[data-sys]').forEach(function (t) {
    t.addEventListener('click', function () {
      $$('[data-sys]').forEach(function (x) { x.setAttribute('aria-selected', x === t ? 'true' : 'false'); });
      $$('[data-pane]').forEach(function (p) { p.classList.toggle('on', p.dataset.pane === t.dataset.sys); });
    });
  });

  /* written terms tick off as they scroll in */
  var checks = $$('[data-checks] li');
  if (checks.length && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { var i = checks.indexOf(e.target); setTimeout(function () { e.target.classList.add('done'); }, i * 220); io.unobserve(e.target); }
      });
    }, { threshold: .6 });
    checks.forEach(function (c) { io.observe(c); });
  } else checks.forEach(function (c) { c.classList.add('done'); });

  /* ================= motion layer ================= */
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };

  /* hero headline: word-by-word rise */
  var h1 = $('.hero h1');
  if (h1 && !reduce) {
    var words = h1.textContent.trim().split(/\s+/);
    h1.setAttribute('aria-label', h1.textContent.trim());
    h1.innerHTML = words.map(function (w, i) { return '<span class="w" aria-hidden="true" style="--i:' + i + '"><span>' + w + '</span></span>'; }).join(' ');
  }

  /* mark elements for scroll reveal, staggering siblings */
  var groups = [
    ['.proof-grid > a', 0.1], ['.bento > .tile', 0.12], ['.who-grid > article', 0.1], ['.steps > li', 0.12], ['.acc > li', 0.08],
    ['.big', 0], ['.sec-lead', 0.1], ['.stabs', 0.15], ['.window', 0.2], ['.where-in > *', 0.12], ['.closing-in > *', 0.12],
    ['.seat .ph', 0], ['.hero-photo .ph', 0.1], ['.belief-grid > article', 0.1], ['.office-grid > article', 0.1], ['.svc-group', 0], ['.prog-grid > a', 0.12], ['.leader', 0], ['.cform', 0], ['.contact-side > *', 0.12], ['.split > div', 0.1], ['.doc-head', 0], ['.doc-body > *', 0.08], ['.cs-card', 0.1], ['.facts-bar > div', 0.1], ['.sv-persona', 0.12], ['.sv-bento > li', 0.08], ['.sv-steps > li', 0.14], ['.sv-diagram', 0], ['.sv-notfit', 0], ['.sv-sign', 0.15], ['.sv-band-text', 0], ['.sv-hero-vis', 0.3], ['.lc-tile', 0.1], ['.lc-info > article', 0.12], ['.lc-card', 0.07], ['.lc-stats > li', 0.1], ['.ar-step', 0], ['.ar-checks li', 0.08], ['.ar-take', 0], ['.ar-vs-col', 0.12], ['.ar-warn', 0], ['.ar-ask li', 0.08], ['.cs2-cards > li', 0.14], ['.cs2-facts > li', 0.1], ['.rs-card', 0.1]
  ];
  var revealEls = [];
  groups.forEach(function (g) {
    $$(g[0]).forEach(function (el, i) { el.setAttribute('data-reveal', ''); el.style.setProperty('--d', (i * g[1]).toFixed(2) + 's'); revealEls.push(el); });
  });
  /* photos inside tiles/cards reveal with their card */
  $$('.tile .ph, .who-grid .ph, .svc-group .ph, .split .ph, .contact-side .ph, .sv-feature, .sv-faq-side .ph, .ar-photo, .cs2-ph, .cs-card.has-ph .ph').forEach(function (el) { el.setAttribute('data-reveal', ''); revealEls.push(el); });
  if (reduce || !('IntersectionObserver' in window)) revealEls.forEach(function (e) { e.classList.add('in'); });
  else {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } });
    }, { threshold: .15, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(function (e) { rio.observe(e); });
  }

  /* count-up on proof numbers */
  $$('.proof-grid b').forEach(function (b) {
    var m = b.textContent.match(/^(\d+)(.*)$/); if (!m) return;
    var n = +m[1], rest = m[2]; b.innerHTML = '<span>' + (reduce ? n : 0) + '</span>' + rest;
    if (reduce || !('IntersectionObserver' in window)) return;
    var sp = b.firstChild, cio = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return; cio.disconnect();
      var t0 = performance.now(), dur = 1400;
      (function tick(t) { var p = clamp((t - t0) / dur, 0, 1); sp.textContent = Math.round(n * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); })(t0);
    }, { threshold: .6 });
    cio.observe(b);
  });

  /* progress bar, condensing header, parallax photos, step line, marquee speed */
  var bar = document.createElement('div'); bar.className = 'progress'; bar.setAttribute('aria-hidden', 'true'); document.body.appendChild(bar);
  var header = $('.site-header'), steps2 = $('.steps'), stepLis = $$('.steps li'), parallax = $$('.ph'), lastY = window.scrollY, vel = 0, anim = null, ticking = false;
  var mq = $('.marquee > div'); if (mq && mq.getAnimations) anim = mq.getAnimations()[0];
  function frame() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight, max = document.documentElement.scrollHeight - vh;
    bar.style.setProperty('--sp', max > 0 ? (y / max).toFixed(4) : 0);
    if (header) {
      header.classList.toggle('scrolled', y > 40);
      var down = y > lastY && y > 400 && !(nav && nav.classList.contains('open')) && !$('.has-sub.open');
      header.classList.toggle('away', down);
    }
    vel = vel * .8 + (y - lastY) * .2; lastY = y;
    if (anim && anim.playbackRate !== undefined) anim.playbackRate = 1 + clamp(Math.abs(vel) / 6, 0, 5);
    if (!reduce) parallax.forEach(function (f) {
      var r = f.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) return;
      var p = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2);
      f.style.setProperty('--py', (clamp(p, -1, 1) * -7).toFixed(2) + '%');
    });
    if (steps2) {
      var sr = steps2.getBoundingClientRect(), pr = clamp((vh * .7 - sr.top) / sr.height, 0, 1);
      steps2.style.setProperty('--p', pr.toFixed(3));
      stepLis.forEach(function (li) { li.classList.toggle('on', li.getBoundingClientRect().top < vh * .7); });
    }
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  addEventListener('scroll', req, { passive: true }); addEventListener('resize', req); frame();
  (function settle() { if (anim && Math.abs(vel) > .05) { vel *= .9; anim.playbackRate = 1 + clamp(Math.abs(vel) / 6, 0, 5); } requestAnimationFrame(settle); })();

  if (fine && !reduce) {
    /* magnetic buttons */
    $$('.btn-dark,.btn-out,.big-btn,.go-btn,.mainnav a.cta').forEach(function (b) {
      b.classList.add('mag');
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.translate = (clamp((e.clientX - r.left - r.width / 2) * .22, -9, 9)) + 'px ' + (clamp((e.clientY - r.top - r.height / 2) * .3, -7, 7)) + 'px';
      });
      b.addEventListener('pointerleave', function () { b.style.translate = ''; });
    });
    /* builder card tilt */
    var card = $('#builder');
    if (card) {
      card.addEventListener('pointermove', function (e) {
        var r = card.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        card.classList.add('tilting');
        card.style.transform = 'perspective(1100px) rotateY(' + (x * 5).toFixed(2) + 'deg) rotateX(' + (-y * 4).toFixed(2) + 'deg)';
      });
      card.addEventListener('pointerleave', function () { card.classList.remove('tilting'); card.style.transform = ''; });
    }
    /* hero light follows the pointer */
    var hero = $('.hero');
    if (hero) hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect(); hero.style.setProperty('--mx', (e.clientX - r.left) + 'px'); hero.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  }
})();
