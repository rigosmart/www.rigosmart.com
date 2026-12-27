/* Rigo Smart Console website: header, mobile menu, reveal on scroll, hero animation, console tabs, battery bars, lightbox. No frameworks. */
(function () {
  'use strict';
  var d = document, w = window, reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* header shadow + mobile menu */
  var top = d.querySelector('.top');
  function onScroll() { if (top) top.classList.toggle('scrolled', w.scrollY > 8); tilt(); }
  var bg = d.querySelector('.burger');
  if (bg) bg.addEventListener('click', function () { d.body.classList.toggle('menu'); });

  /* reveal on scroll (also fills the battery bars and counts the stats) */
  var io = 'IntersectionObserver' in w ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); count(e.target); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: .08 }) : null;
  d.querySelectorAll('.rv,.bat,.stats').forEach(function (el) { if (io && !reduce) io.observe(el); else el.classList.add('in'); });
  function count(el) {
    if (!el.classList.contains('stats') || reduce) return;
    el.querySelectorAll('b[data-n]').forEach(function (b) {
      var n = +b.dataset.n, s = b.dataset.s || '', t0 = performance.now();
      (function step(t) { var k = Math.min(1, (t - t0) / 1400), v = Math.round(n * (1 - Math.pow(1 - k, 3))); b.textContent = v + s; if (k < 1) requestAnimationFrame(step); })(t0);
    });
  }

  /* hero screenshot: tilted back, it straightens as you scroll */
  var tl = d.querySelector('.tilt');
  function tilt() {
    if (!tl || reduce) return;
    var r = tl.getBoundingClientRect(), h = w.innerHeight, k = Math.max(0, Math.min(1, (h - r.top) / (h * .9)));
    tl.style.setProperty('--tilt', (22 * (1 - k)).toFixed(2) + 'deg');
    tl.style.setProperty('--tsc', (.94 + .06 * k).toFixed(3));
  }
  w.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* hero background: a live meter bridge, 64 channels breathing to a slow beat */
  var cv = d.querySelector('.hero-bg');
  if (cv && cv.getContext && !reduce) {
    var c = cv.getContext('2d'), N = 64, lv = new Float32Array(N), pk = new Float32Array(N), ph = [], t = 0, run = true;
    for (var i = 0; i < N; i++) ph.push(Math.random() * 6.28);
    var size = function () { var r = w.devicePixelRatio || 1; cv.width = cv.clientWidth * r; cv.height = cv.clientHeight * r; };
    size(); w.addEventListener('resize', size);
    new IntersectionObserver(function (e) { run = e[0].isIntersecting; if (run) requestAnimationFrame(draw); }).observe(cv);
    var draw = function () {
      if (!run) return;
      t += 1 / 60;
      var W = cv.width, H = cv.height, gw = W / N, beat = Math.pow(Math.max(0, Math.sin(t * 3.6)), 8);
      c.clearRect(0, 0, W, H);
      for (var i = 0; i < N; i++) {
        var x = i / N, env = .35 + .65 * Math.exp(-Math.pow((x - .5) * 2.2, 2));
        var v = env * (.32 + .28 * Math.sin(t * 1.3 + ph[i]) + .22 * Math.sin(t * 2.9 + ph[i] * 2) + .35 * beat * (i % 4 === 0 ? 1 : .4));
        v = Math.max(.04, Math.min(1, v)); lv[i] += (v - lv[i]) * .18; pk[i] = Math.max(lv[i], pk[i] - .004);
        var bh = lv[i] * H * .82, segs = Math.floor(bh / (8 * (w.devicePixelRatio || 1)));
        for (var s = 0; s < segs; s++) {
          var y = H - (s + 1) * 8 * (w.devicePixelRatio || 1), f = s / (H * .82 / (8 * (w.devicePixelRatio || 1)));
          c.fillStyle = f > .86 ? 'rgba(255,77,77,.9)' : f > .7 ? 'rgba(255,210,63,.75)' : 'rgba(255,107,61,' + (.25 + f * .5) + ')';
          c.fillRect(i * gw + gw * .2, y, gw * .6, 5 * (w.devicePixelRatio || 1));
        }
        c.fillStyle = 'rgba(255,255,255,.55)';
        c.fillRect(i * gw + gw * .2, H - pk[i] * H * .82 - 4, gw * .6, 2 * (w.devicePixelRatio || 1));
      }
      requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  }

  /* console tabs */
  d.querySelectorAll('.switch').forEach(function (sw) {
    var bs = sw.querySelectorAll('.tabs button'), ps = sw.querySelectorAll('.pane');
    bs.forEach(function (b, i) { b.addEventListener('click', function () { bs.forEach(function (x, j) { x.classList.toggle('on', i === j); x.setAttribute('aria-selected', i === j); ps[j].classList.toggle('on', i === j); }); }); });
  });

  /* platform pictures under the hero open their tab in the device section */
  d.querySelectorAll('.mini[data-dev]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var sec = d.getElementById('devices'); if (!sec) return; e.preventDefault();
      var b = sec.querySelectorAll('.tabs button')[+a.getAttribute('data-dev')]; if (b) b.click();
      sec.scrollIntoView({ behavior: 'smooth' });
    });
  });

  /* lightbox: every screenshot opens large; one more click shows the 8K original at 100 % */
  var items = [].slice.call(d.querySelectorAll('[data-full]'));
  if (!items.length) return;
  var en = d.documentElement.lang !== 'tr';
  var lb = d.createElement('div'); lb.className = 'lb'; lb.setAttribute('role', 'dialog');
  lb.innerHTML = '<div class="lb-top"><b></b><span class="res"></span><span class="sp"></span><a class="org" target="_blank" rel="noopener">' + (en ? 'Open original' : 'Orijinali aç') + '</a><button type="button" class="x">' + (en ? 'Close' : 'Kapat') + ' ✕</button></div>' +
    '<div class="lb-view"><img alt=""></div><button class="lb-nav p" type="button" aria-label="Previous">‹</button><button class="lb-nav n" type="button" aria-label="Next">›</button>';
  d.body.appendChild(lb);
  var im = lb.querySelector('img'), vw = lb.querySelector('.lb-view'), at = 0;
  function show(i) {
    at = (i + items.length) % items.length; var el = items[at];
    im.src = el.dataset.mid || el.dataset.full; im.alt = el.dataset.title || '';
    lb.querySelector('b').textContent = el.dataset.title || '';
    lb.querySelector('.res').textContent = el.dataset.res || '';
    lb.querySelector('.org').href = el.dataset.full;
    vw.classList.remove('full'); lb.classList.add('on'); d.body.style.overflow = 'hidden';
  }
  function close() { lb.classList.remove('on'); d.body.style.overflow = ''; im.removeAttribute('src'); }
  items.forEach(function (el, i) { el.addEventListener('click', function (e) { e.preventDefault(); show(i); }); });
  lb.querySelector('.x').onclick = close;
  lb.querySelector('.p').onclick = function () { show(at - 1); };
  lb.querySelector('.n').onclick = function () { show(at + 1); };
  vw.addEventListener('click', function (e) {
    if (e.target !== im) { close(); return; }
    var el = items[at];
    if (!vw.classList.contains('full')) {
      var fx = e.offsetX / im.clientWidth, fy = e.offsetY / im.clientHeight;
      im.src = el.dataset.full; vw.classList.add('full');
      im.onload = function () { vw.scrollLeft = fx * im.scrollWidth - vw.clientWidth / 2; vw.scrollTop = fy * im.scrollHeight - vw.clientHeight / 2; im.onload = null; };
    } else { vw.classList.remove('full'); im.src = el.dataset.mid || el.dataset.full; }
  });
  d.addEventListener('keydown', function (e) {
    if (!lb.classList.contains('on')) return;
    if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') show(at - 1); else if (e.key === 'ArrowRight') show(at + 1);
  });
})();
