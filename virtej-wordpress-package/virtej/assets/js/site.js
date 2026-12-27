(function () {
  var nav = document.getElementById('mainnav');
  var tgl = document.querySelector('.navtoggle');
  if (tgl && nav) tgl.addEventListener('click', function () {
    var o = nav.classList.toggle('open');
    tgl.setAttribute('aria-expanded', o);
  });
  document.querySelectorAll('.has-sub > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var li = b.parentElement, o = li.classList.toggle('open');
      b.setAttribute('aria-expanded', o);
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.has-sub.open').forEach(function (l) { l.classList.remove('open'); });
  });
})();
