// Each drawing moves for under five seconds when it first comes into view; tap to replay.
(function () {
  'use strict';
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function play(b) { [].forEach.call(b.querySelectorAll('animate'), function (a) { if (a.beginElement) a.beginElement(); }); }
  var moves = [].slice.call(document.querySelectorAll('.move'));
  moves.forEach(function (b) { b.onclick = function () { play(b); }; });
  if (!window.IntersectionObserver) return;
  var seen = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { play(e.target); seen.unobserve(e.target); } });
  }, { threshold: 0.7 });
  moves.forEach(function (b) { seen.observe(b); });
})();
