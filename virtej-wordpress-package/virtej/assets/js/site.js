(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* mobile nav + dropdowns */
  var nav = $('#mainnav'), tgl = $('.navtoggle');
  if (tgl && nav) tgl.addEventListener('click', function () { tgl.setAttribute('aria-expanded', nav.classList.toggle('open')); });
  $$('.has-sub > button').forEach(function (b) {
    b.addEventListener('click', function () { b.setAttribute('aria-expanded', b.parentElement.classList.toggle('open')); });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') $$('.has-sub.open').forEach(function (l) { l.classList.remove('open'); });
  });

  /* hero glow follows the pointer */
  var hero = $('#hero');
  if (hero && !reduce) hero.addEventListener('pointermove', function (e) {
    var r = hero.getBoundingClientRect();
    hero.style.setProperty('--mx', (e.clientX - r.left) + 'px');
    hero.style.setProperty('--my', (e.clientY - r.top) + 'px');
  });

  /* office working-hours board */
  var board = $('#board');
  if (board) {
    var rows = $$('.row', board), status = $('[data-status]', board), nowBtn = $('[data-now]', board);
    var DAY = 24 * 60, cursorMin = null; // minutes since 00:00 UTC; null = live
    function offsetMin(tz, d) {
      var p = new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }).formatToParts(d), o = {};
      p.forEach(function (x) { o[x.type] = +x.value; });
      return Math.round((Date.UTC(o.year, o.month - 1, o.day, o.hour, o.minute) - Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate(), d.getUTCHours(), d.getUTCMinutes())) / 60000);
    }
    var base = new Date();
    rows.forEach(function (r) {
      r._off = offsetMin(r.dataset.tz, base);
      r.innerHTML = '<div class="who"><b>' + r.dataset.city + '</b><time></time></div><div class="track"><span class="cursor"></span></div>';
      var start = ((9 * 60 - r._off) % DAY + DAY) % DAY, len = 9 * 60, track = r.querySelector('.track');
      function seg(a, w) { var s = document.createElement('span'); s.className = 'work'; s.style.left = (a / DAY * 100) + '%'; s.style.width = (w / DAY * 100) + '%'; track.insertBefore(s, track.firstChild); }
      if (start + len > DAY) { seg(start, DAY - start); seg(0, start + len - DAY); } else seg(start, len);
      r._track = track; r._time = r.querySelector('time'); r._cur = r.querySelector('.cursor');
    });
    function fmt(m) { var h = Math.floor(m / 60) % 24, mm = m % 60, ap = h >= 12 ? 'PM' : 'AM'; return ((h % 12) || 12) + ':' + String(mm).padStart(2, '0') + ' ' + ap; }
    function paint() {
      var now = new Date(), live = cursorMin === null;
      var c = live ? now.getUTCHours() * 60 + now.getUTCMinutes() : cursorMin, on = [];
      rows.forEach(function (r) {
        var local = ((c + r._off) % DAY + DAY) % DAY, work = local >= 540 && local < 1080;
        r.classList.toggle('on', work); r._time.textContent = fmt(local) + (work ? ' · at desk' : ' · off hours');
        r._cur.style.left = (c / DAY * 100) + '%';
        r._cur.style.top = '-1rem'; r._cur.style.bottom = '-1rem';
        if (work) on.push(r.dataset.city);
      });
      var who = on.length === 0 ? 'no office is at their desk' : on.length === 3 ? 'all three offices are at their desks' : on.join(' and ') + (on.length === 1 ? ' is at their desk' : ' are at their desks');
      status.textContent = (live ? 'Right now, ' : 'At ' + fmt(c) + ' UTC, ') + who + '.';
      nowBtn.hidden = live;
    }
    function scrub(e) {
      var t = rows[0]._track.getBoundingClientRect();
      cursorMin = Math.max(0, Math.min(DAY - 1, Math.round((e.clientX - t.left) / t.width * DAY / 15) * 15)); paint();
    }
    var drag = false;
    rows.forEach(function (r) {
      r._track.addEventListener('pointerdown', function (e) { drag = true; r._track.setPointerCapture(e.pointerId); scrub(e); });
      r._track.addEventListener('pointermove', function (e) { if (drag) scrub(e); });
      r._track.addEventListener('pointerup', function () { drag = false; });
    });
    nowBtn.addEventListener('click', function () { cursorMin = null; paint(); });
    paint(); setInterval(function () { if (cursorMin === null) paint(); }, 15000);
  }

  /* services accordion */
  $$('[data-acc] > li').forEach(function (li, _, all) {
    $('button', li).addEventListener('click', function () {
      var was = li.classList.contains('open');
      all.forEach(function (x) { x.classList.remove('open'); $('button', x).setAttribute('aria-expanded', 'false'); });
      if (!was) { li.classList.add('open'); $('button', li).setAttribute('aria-expanded', 'true'); }
    });
  });

  /* solution visuals start when they scroll into view */
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: .15 }) : null;
  $$('[data-panel]').forEach(function (p) {
    if (io) io.observe(p); else p.classList.add('in');
  });
  $$('.viz-flow').forEach(function (v) { v.style.setProperty('--vw', v.clientWidth - 28 + 'px'); });

  /* statement: words light up as you scroll */
  var sc = $('[data-scrub]');
  if (sc) {
    sc.innerHTML = sc.textContent.trim().split(/\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    var words = $$('.w', sc);
    var upd = function () {
      var r = sc.getBoundingClientRect(), vh = window.innerHeight;
      var p = Math.max(0, Math.min(1, (vh * .85 - r.top) / (vh * .55 + r.height * .4)));
      var n = Math.round(p * words.length);
      words.forEach(function (w, i) { w.classList.toggle('lit', i < n); });
    };
    if (reduce) words.forEach(function (w) { w.classList.add('lit'); }); else { addEventListener('scroll', upd, { passive: true }); upd(); }
  }

  /* process line fills as you scroll */
  var steps = $('.steps');
  if (steps && !reduce) {
    var fill = function () {
      var r = steps.getBoundingClientRect(), vh = window.innerHeight;
      steps.style.setProperty('--p', Math.max(0, Math.min(100, (vh * .8 - r.top) / (r.height + vh * .2) * 130)) + '%');
    };
    addEventListener('scroll', fill, { passive: true }); fill();
  } else if (steps) steps.style.setProperty('--p', '100%');
})();
