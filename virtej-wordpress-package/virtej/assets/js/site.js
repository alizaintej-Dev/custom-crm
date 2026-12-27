(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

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
        var li = document.createElement('li'); li.className = 'seat';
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
      go.href = '/contact/?need=' + encodeURIComponent(mode + ': ' + q);
    }
    function setMode(m) {
      mode = m; sel = {}; var s = MODES[m].start; Object.keys(s).forEach(function (k) { sel[k] = s[k]; });
      $$('[data-mode]', bd).forEach(function (t) { t.setAttribute('aria-selected', t.dataset.mode === m ? 'true' : 'false'); });
      note.textContent = MODES[m].note; renderChips(); renderSeats();
    }
    $$('[data-mode]', bd).forEach(function (t) { t.addEventListener('click', function () { setMode(t.dataset.mode); }); });
    setMode('augment');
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
})();
