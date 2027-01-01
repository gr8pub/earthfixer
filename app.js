(function () {
  'use strict';
  var C = window.EF || {}, $ = function (id) { return document.getElementById(id); };
  var KEY = 'ef-week-v1', state = {};
  var items = [['s', 'Wall holds', 3, 35], ['w', 'Warm activity (15 minutes)', 5, 75], ['b', 'Strength session', 2, 30], ['t', 'My group', 1, 60]];
  try { state = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
  function draw() {
    var got = 0;
    items.forEach(function (it) { for (var i = 0; i < it[2]; i++) if (state[it[0] + i]) got += it[3] / it[2]; });
    var pct = Math.round(got / 2);
    $('bar').firstChild.style.width = pct + '%';
    $('bar').setAttribute('aria-valuenow', pct);
    $('status').textContent = pct >= 100 ? 'Floor met. That is your first rung this week.' : Math.round(got) + ' of 200 minutes.';
  }
  function build() {
    $('ticks').textContent = '';
    items.forEach(function (it) {
      for (var i = 0; i < it[2]; i++) {
        var l = document.createElement('label'), c = document.createElement('input'), k = it[0] + i;
        l.className = 'tick'; c.type = 'checkbox'; c.checked = !!state[k];
        c.onchange = (function (k) { return function () { state[k] = this.checked; save(); draw(); }; })(k);
        l.appendChild(c); l.appendChild(document.createTextNode(it[1] + (it[2] > 1 ? ' ' + (i + 1) : '')));
        $('ticks').appendChild(l);
      }
    });
    draw();
  }
  $('reset').onclick = function () { state = {}; save(); build(); };
  build();

  var PK = 'ef-pick-v1', moves = ['squats to a chair', 'lunges', 'step-ups'];
  function today() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function show(p) { $('picked').textContent = "Today: wall or knee press-ups, plus " + p.two.join(' and ') + '.'; $('pick').disabled = true; $('pick').textContent = 'Picked for today \u2713'; }
  var last = null;
  try { last = JSON.parse(localStorage.getItem(PK)); } catch (e) {}
  if (last && last.day === today() && last.two) show(last);
  if ('IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (e) {
      if (e[0].isIntersecting) { $('pick').classList.add('seen'); seen.disconnect(); }
    }, { threshold: 1 });
    seen.observe($('pick'));
  }
  $('pick').onclick = function () {
    var left = Math.floor(Math.random() * moves.length);
    var p = { day: today(), two: moves.filter(function (m, i) { return i !== left; }) };
    try { localStorage.setItem(PK, JSON.stringify(p)); } catch (e) {}
    show(p);
    $('picked').classList.add('new');
  };

  var checks = [].slice.call(document.querySelectorAll('.chk'));
  checks.forEach(function (c) { c.onchange = function () {
    var n = checks.filter(function (x) { return x.checked; }).length;
    $('verdict').textContent = n === 4 ? 'Checked. Share it with its source.' : n + ' of 4. Hold it for now.';
  }; });

  var headers = { apikey: C.key, 'Content-Type': 'application/json' };
  function line(text, tag) {
    var li = document.createElement('li');
    if (tag) { var s = document.createElement('span'); s.className = 'tag'; s.textContent = tag + ' '; li.appendChild(s); }
    li.appendChild(document.createTextNode(text));
    $('wall').appendChild(li);
  }
  fetch(C.api + '?select=area,body&status=eq.live&order=created_at.desc&limit=30', { headers: headers })
    .then(function (r) { if (!r.ok) throw 0; return r.json(); })
    .then(function (rows) {
      $('wall').textContent = '';
      if (!rows.length) line('Nothing here yet. Yours could be the first.');
      rows.forEach(function (r) { line(r.body, r.area); });
    })
    .catch(function () { $('wall').textContent = ''; line("The wall can't load just now. The rest of the page still works."); });

  $('form').onsubmit = function (e) {
    e.preventDefault();
    var body = $('body').value.trim(), out = $('sent'), btn = this.querySelector('button');
    if ($('hp').value) return;
    if (body.length < 10 || /https?:\/\/|www\.|@/i.test(body)) { out.textContent = 'Write 10 to 200 characters, with no links or email addresses.'; return; }
    btn.disabled = true; out.textContent = 'Sending...';
    fetch(C.api, { method: 'POST', headers: Object.assign({ Prefer: 'return=minimal' }, headers), body: JSON.stringify({ area: $('area').value, body: body }) })
      .then(function (r) { if (!r.ok) throw 0; out.textContent = 'Thank you. It will appear once someone has read it.'; $('body').value = ''; })
      .catch(function () { out.textContent = "That didn't send. Please try again later."; })
      .then(function () { btn.disabled = false; });
  };

  var p = $('contact');
  function link(href, text) { var a = document.createElement('a'); a.href = href; a.textContent = text; p.appendChild(a); p.appendChild(document.createTextNode(' ')); }
  if (C.contact) { p.appendChild(document.createTextNode('Found an error, or want something removed? ')); link('mailto:' + C.contact, C.contact); }
  if (/^https:\/\//.test(C.newsletter || '')) link(C.newsletter, 'Read the EarthFixer newsletter');
})();
