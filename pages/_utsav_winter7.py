"""bond-utsav-winter7.html: bond-utsav-winter5.html (hand-made) with a new hero fold, after the user's reference
video (main333.mp4, 2026-12-14).

  The pines stand bare (no baubles, star, hat, cane or gifts) and a log cabin with a lit window and a smoking
  chimney sits on the snow left of the tall pine. Then Santa, on foot with his sack, walks in from the right
  and on to the cabin at one steady pace. He never stops: each gift drops from his sack as he passes its spot.
  1. at the two small pines a red and a green gift drop;
  2. under the ring a red gift drops; its lid pops in a burst of gold and the Deal of
     the Day rises out of it, coming into focus, while the gift fades;
  3. in front of the card he walks on, a white and a gold gift drop at the tall pine, and he stops at the cabin.
About 6 s, once a load. Where the cabin does not fit (stacked layouts) he walks out past the left edge instead.
Reduced motion or no script: no walk, everything already in place and the card simply stands (after 12 s at the
latest whatever happens). Written from winter5; do not edit the page by hand.
"""
import pathlib

HERE = pathlib.Path(__file__).parent
s = (HERE / 'bond-utsav-winter5.html').read_text(encoding='utf-8')


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


# ---- Santa, facing left: sack on his back, two leg poses that swap as he walks, a swinging arm ----
SANTA = (
    '<svg class="bu-santa" viewBox="0 0 64 104" aria-hidden="true" focusable="false"><g class="bu-santa__body">'
    '<path d="M36 34 Q60 28 61 54 Q61 74 45 74 Q32 72 33 52Z" fill="#8b5a2b"/>'
    '<path d="M40 40 Q48 36 54 42" fill="none" stroke="#5e3b19" stroke-width="2" stroke-linecap="round"/>'
    '<g class="bu-santa__legs-a" stroke-linecap="round"><path d="M25 80 L19 94 M35 80 L40 94" stroke="#a50d24" stroke-width="8"/>'
    '<ellipse cx="16" cy="97" rx="7" ry="3.6" fill="#1b1410"/><ellipse cx="41" cy="97" rx="6" ry="3.6" fill="#1b1410"/></g>'
    '<g class="bu-santa__legs-b" stroke-linecap="round"><path d="M27 80 L27 94 M33 80 L33 94" stroke="#a50d24" stroke-width="8"/>'
    '<ellipse cx="24" cy="97" rx="7" ry="3.6" fill="#1b1410"/><ellipse cx="34" cy="97" rx="6" ry="3.6" fill="#1b1410"/></g>'
    '<path d="M18 50 Q20 42 30 42 Q40 42 42 50 L45 80 Q30 84 15 80Z" fill="#c8102e"/>'
    '<rect x="14" y="76" width="32" height="7" rx="3.5" fill="#f4f7fb"/>'
    '<rect x="16" y="62" width="28" height="6" fill="#1b1410"/><rect x="25.5" y="60.5" width="9" height="9" rx="1.5" fill="none" stroke="#e9c66a" stroke-width="2"/>'
    '<g class="bu-santa__arm"><path d="M26 50 L17 66" stroke="#c8102e" stroke-width="7" stroke-linecap="round"/>'
    '<circle cx="16" cy="67" r="4" fill="#f4f7fb"/><circle cx="15" cy="71" r="3.6" fill="#1b1410"/></g>'
    '<circle cx="28" cy="30" r="9" fill="#f5cba7"/>'
    '<path d="M18 30 Q17 51 28 53 Q39 51 38 30 Q33 37 28 36 Q23 37 18 30Z" fill="#f4f7fb"/>'
    '<path d="M20 35 Q24 32 28 35 Q24 38 20 35Z" fill="#e7ecf3"/><circle cx="21.5" cy="31.5" r="2.2" fill="#e89a82"/>'
    '<circle cx="23" cy="27" r="1.3" fill="#2a1a10"/>'
    '<path d="M18 24 Q22 7 38 11 Q47 15 48 27 Q43 20 38 22 L38 24Z" fill="#c8102e"/>'
    '<rect x="16" y="20" width="24" height="7" rx="3.5" fill="#f4f7fb"/><circle cx="48" cy="28" r="4" fill="#f4f7fb"/>'
    '</g></svg>')


def gift(col, rib, a, lid_class=''):
    """A wrapped box 40 wide and 40*a tall, lid and bow on top. The SVG is 44 wide; its height is returned too."""
    bh = round(40 * a)
    H = bh + 19
    svg = (f'<svg viewBox="-2 0 44 {H}" aria-hidden="true" focusable="false">'
           f'<rect x="1" y="19" width="38" height="{bh}" fill="{col}"/><rect x="20" y="19" width="19" height="{bh}" fill="rgb(0 0 0 / .2)"/>'
           f'<rect x="17" y="19" width="6" height="{bh}" fill="{rib}"/><rect x="1" y="{19 + bh * .42:.1f}" width="38" height="5" fill="{rib}"/>'
           f'<g{lid_class}><rect x="-1" y="12" width="42" height="8" rx="1.5" fill="{col}"/><rect x="-1" y="12" width="42" height="2.5" fill="rgb(255 255 255 / .22)"/>'
           f'<rect x="17" y="12" width="6" height="8" fill="{rib}"/>'
           f'<path d="M20 12 Q9 1 7 8 Q8 13 20 12Z M20 12 Q31 1 33 8 Q32 13 20 12Z" fill="none" stroke="{rib}" stroke-width="2.4"/></g></svg>')
    return svg, 44 / H


# where each gift lands, in ring radii from the ring's centre (read off the reference video), and its width in R/280
GIFTS = [  # (key, x, width, colour, ribbon, height/width)
    ('r1', .68, 26, '#14563f', '#e9c66a', .8), ('r2', .79, 20, '#b3182b', '#e9c66a', 1.25),
    ('mid', 0, 30, '#b3182b', '#e9c66a', .85),
    ('l1', -.77, 24, '#d4af37', '#8f1424', .8), ('l2', -.67, 20, '#efe6cf', '#b3182b', .75)]
GIFT_HTML = ''
for key, x, wu, col, rib, a in GIFTS:
    svg, ratio = gift(col, rib, a, ' class="bu-gift__lid"' if key == 'mid' else '')
    GIFT_HTML += f'<div class="bu-gift" data-k="{key}" data-x="{x}" data-w="{wu}" data-r="{ratio:.4f}">{svg}</div>'

# ---- the cabin: logs, a snowy red roof, a lit window, a door with a wreath, smoke from the chimney ----
HOUSE = (
    '<svg class="bu-house" viewBox="0 0 140 122" aria-hidden="true" focusable="false">'
    '<g class="bu-house__smoke" fill="rgb(210 216 226 / .28)" style="filter:blur(1.5px)"><circle cx="102" cy="6" r="5"/><circle cx="102" cy="6" r="5"/><circle cx="102" cy="6" r="5"/></g>'
    '<rect x="95" y="18" width="13" height="28" fill="#6b3a2a"/><rect x="92" y="14" width="19" height="7" rx="3.5" fill="#f4f7fb"/>'
    '<rect x="14" y="58" width="112" height="60" fill="#7a4a2b"/>'
    '<path d="M14 67 H126 M14 76 H126 M14 85 H126 M14 94 H126 M14 103 H126 M14 112 H126" stroke="#5d361d" stroke-width="1.4"/>'
    '<path d="M6 62 L70 15 L134 62Z" fill="#a3182b"/>'
    '<path d="M6 62 L70 15 L134 62" fill="none" stroke="#f4f7fb" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
    '<rect x="70" y="72" width="38" height="28" fill="#ffd36b" style="filter:drop-shadow(0 0 8px rgb(255 200 90 / .8))"/>'
    '<path d="M89 72 V100 M70 86 H108" stroke="#6b3a1e" stroke-width="2.4"/><rect x="70" y="72" width="38" height="28" fill="none" stroke="#5a3018" stroke-width="3"/>'
    '<rect x="24" y="78" width="24" height="40" rx="2" fill="#3e2413"/>'
    '<circle cx="36" cy="91" r="6.5" fill="none" stroke="#1f7a3a" stroke-width="3.2"/><circle cx="36" cy="97" r="2" fill="#c8102e"/>'
    '<path d="M-2 122 Q4 112 30 115 Q70 110 104 115 Q132 111 142 119 V122Z" fill="#f4f7fb"/>'
    '</svg>')

rep('<!-- WINTER5: a copy of bond-utsav-winter2.html with a calmer scene: three pines, less glitter, a fainter reflection. -->',
    '<!-- WINTER7: written by pages/_utsav_winter7.py from bond-utsav-winter5.html; do not edit by hand. Bare pines and a\n'
    '     cabin; Santa walks in, leaves gifts, and the Deal of the Day rises out of the one he sets under the ring. -->')
a = '<section class="bond-utsav-hero" aria-labelledby="bond-utsav-hero-title">'
rep(a, a + '<canvas class="bu-dust" aria-hidden="true"></canvas>' + HOUSE + GIFT_HTML + SANTA)

# the bare scene: no baubles, star, gifts, hat or cane on the canvas (the gifts are Santa's now)
i = s.index('    // decorations: baubles')
j = s.index('    // the foot of the hero fades')
s = s[:i] + s[j:]
# the scene publishes its geometry, so the cabin, gifts and Santa stand on its horizon at any width
rep('geo = layout(); scene();', "geo = layout(); scene(); hero.buGeo = geo; hero.dispatchEvent(new Event('bu-geo'));")

CSS = '''<style id="bu-walk-css">
  /* WINTER7: the cabin, the gifts and Santa's walk (script at the end of <body>). These are layers over the hero. */
  .bond-utsav-hero > .bu-dust, .bond-utsav-hero > .bu-house, .bond-utsav-hero > .bu-gift, .bond-utsav-hero > .bu-santa {
    position: absolute; left: 0; top: 0; pointer-events: none; }
  .bond-utsav-hero > .bu-dust { z-index: 8; width: 100%; height: 100%; }
  .bond-utsav-hero > .bu-house { z-index: 5; height: auto; overflow: visible; filter: drop-shadow(0 6px 14px rgb(0 0 0 / .5)); }
  .bond-utsav-hero > .bu-gift { z-index: 6; }
  .bond-utsav-hero > .bu-gift svg { display: block; width: 100%; height: auto; overflow: visible; }
  .bond-utsav-hero > .bu-santa { z-index: 7; height: auto; overflow: visible; filter: drop-shadow(0 4px 10px rgb(0 0 0 / .45)); }
  /* the hero's copy lines up with the listing below: the same 1200px container plus the listing shell's own inset */
  .bond-utsav-hero { padding-left: calc(max(0px, (100% - 1200px) / 2) + var(--utsav-night-shell-pad, 16px)); }
  .bu-house, .bu-gift, .bu-santa { visibility: hidden; }
  .bu-placed .bu-house, .bu-placed .bu-santa, .bu-gift.is-in { visibility: visible; }
  .bu-gift__lid { transform-box: fill-box; transform-origin: 50% 100%; }

  /* the walk: two leg poses swap, the arm swings, the body bobs */
  .bu-santa__legs-b { opacity: 0; }
  .bu-santa__arm { transform-box: fill-box; transform-origin: 80% 10%; }
  .bu-santa__body { transform-box: fill-box; transform-origin: 50% 100%; transition: transform .3s ease; }
  .bu-santa.is-walking .bu-santa__legs-a { animation: bu-step .44s steps(1) infinite; }
  .bu-santa.is-walking .bu-santa__legs-b { animation: bu-step .44s steps(1) infinite reverse; }
  .bu-santa.is-walking .bu-santa__arm { animation: bu-swing .44s ease-in-out infinite alternate; }
  .bu-santa.is-walking .bu-santa__body { animation: bu-bob .22s ease-in-out infinite alternate; }
  @keyframes bu-step { 0% { opacity: 1; } 50% { opacity: 0; } }
  @keyframes bu-swing { from { transform: rotate(-16deg); } to { transform: rotate(18deg); } }
  @keyframes bu-bob { from { transform: translateY(0); } to { transform: translateY(-2.5%); } }

  /* the chimney smokes, slowly, for good */
  .bu-house__smoke circle { transform-box: fill-box; transform-origin: center; animation: bu-smoke 4.2s ease-out infinite; opacity: 0; }
  .bu-house__smoke circle:nth-child(2) { animation-delay: 1.4s; }
  .bu-house__smoke circle:nth-child(3) { animation-delay: 2.8s; }
  @keyframes bu-smoke { 0% { opacity: 0; transform: translate(0, 0) scale(.6); } 20% { opacity: .9; }
    100% { opacity: 0; transform: translate(-10px, -34px) scale(2.2); } }

  /* the card waits for its delivery; without script, under reduced motion or after 12 s it simply stands */
  .bu-js:not(.bu-santa-done) .bu-hero-art .bond-utsav-deal { opacity: 0; }
  @media (prefers-reduced-motion: reduce) { .bu-js .bu-hero-art .bond-utsav-deal { opacity: 1; } .bu-house__smoke { display: none; } }
</style>
<script>document.documentElement.classList.add('bu-js');setTimeout(function(){document.documentElement.classList.add('bu-santa-done')},12000)</script>
'''
rep('</head>', CSS + '</head>')

JS = r'''<script>
// WINTER7: Santa's walk. Everything stands on the scene's horizon, placed from its live geometry (hero.buGeo).
(function () {
  var root = document.documentElement, hero = document.querySelector('.bond-utsav-hero');
  var deal = hero && hero.querySelector('.bond-utsav-deal'), santa = hero && hero.querySelector('.bu-santa');
  var house = hero && hero.querySelector('.bu-house'), copy = hero && hero.querySelector('.bond-utsav-hero__copy'), cv = hero && hero.querySelector('.bu-dust');
  if (!deal || !santa || !house || !copy || !cv) { root.classList.add('bu-santa-done'); return; }
  var gifts = {}; [].forEach.call(hero.querySelectorAll('.bu-gift'), function (e) { gifts[e.dataset.k] = e; });
  var mid = gifts.mid, lid = mid.querySelector('.bu-gift__lid');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches || !deal.animate;

  // in ring radii R from the ring's centre, after the reference video: the cabin's centre and width, Santa's height
  var HOUSE_X = -1.30, HOUSE_W = .48, SANTA_H = .42, SANTA_W = SANTA_H * 64 / 104;
  var g, u, sx = 2.2, hasHouse, endX;   // sx: Santa's centre, in R from the ring's centre
  function px(fx) { return g.cx + fx * g.R; }
  function place() {
    g = hero.buGeo; u = g.R / 280;
    var hw = HOUSE_W * g.R, hh = hw * 122 / 140;
    // side by side, the copy is to the left of the scene: nothing may stand on it. Stacked, the screen's left edge.
    // the copy's box is wider than its words: measure the lines of words (and the button) level with the cabin
    var top = hero.getBoundingClientRect().top + g.hy + 3 - hh, cr = { right: 0 };
    function take(r) { if (r.bottom > top && r.width) cr.right = Math.max(cr.right, r.right); }
    var tw = document.createTreeWalker(copy, NodeFilter.SHOW_TEXT), rg = document.createRange(), n;
    while ((n = tw.nextNode())) { if (!n.data.trim()) continue; rg.selectNodeContents(n); [].forEach.call(rg.getClientRects(), take); }
    copy.querySelectorAll('a, svg').forEach(function (e) { take(e.getBoundingClientRect()); });
    var side = cr.right < px(-1);
    var clear = side ? cr.right - hero.getBoundingClientRect().left + 12 : 4;
    hasHouse = px(HOUSE_X) - hw / 2 > clear;          // no room for the cabin: none, and he stops clear of the copy (or, stacked, walks out)
    house.style.display = hasHouse ? '' : 'none';
    house.style.width = hw + 'px'; house.style.transform = 'translate(' + (px(HOUSE_X) - hw / 2) + 'px,' + (g.hy + 3 - hh) + 'px)';
    endX = hasHouse ? HOUSE_X + .22 : side ? Math.max(-1.08, (clear - g.cx) / g.R + SANTA_W / 2) : -(g.cx + SANTA_W * g.R) / g.R - .2;
    Object.keys(gifts).forEach(function (k) { var e = gifts[k], w = e.dataset.w * u, h = w / e.dataset.r;
      e.style.width = w + 'px'; e.style.transform = 'translate(' + (px(+e.dataset.x) - w / 2) + 'px,' + (g.hy + 2 - h) + 'px)'; });
    santaAt(sx);
    root.classList.add('bu-placed');
  }
  function santaAt(fx) {
    sx = fx; var w = SANTA_W * g.R, h = SANTA_H * g.R;
    santa.style.width = w + 'px'; santa.style.transform = 'translate(' + (px(fx) - w / 2) + 'px,' + (g.hy + 3 - h) + 'px)';
  }
  function finish() {                                  // the end state: every gift down, the card up, Santa home
    ['r1', 'r2', 'l1', 'l2'].forEach(function (k) { gifts[k].classList.add('is-in'); });
    mid.classList.remove('is-in'); santa.classList.remove('is-walking');
    if (g) santaAt(endX);
    root.classList.add('bu-santa-done');
  }
  hero.addEventListener('bu-geo', function () { place(); if (cv.width) sizeDust(); });
  if (!hero.buGeo) { root.classList.add('bu-santa-done'); return; }   // the scene script did not run: the card stands, nothing walks
  place();
  if (reduce) { finish(); return; }

  // ---- gold dust: a particle canvas over the hero ----
  var dpr = Math.min(devicePixelRatio || 1, 2), cx = cv.getContext('2d'), parts = [], W, H;
  function sizeDust() { W = hero.clientWidth; H = hero.clientHeight; cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cx.setTransform(dpr, 0, 0, dpr, 0, 0); }
  sizeDust();
  function puff(x, y, n, spd, life, up) {
    for (var i = 0; i < n; i++) { var a = Math.random() * 6.283, v = spd * (.2 + Math.random() * .8);
      parts.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v * .6 - (up || 0), l: 0, L: life * (.5 + Math.random() * .7),
                   r: .5 + Math.random() * 1.8, w: Math.random() < .3 }); }
  }
  function dust(dt) {
    cx.clearRect(0, 0, W, H); cx.globalCompositeOperation = 'lighter';
    for (var i = parts.length - 1; i >= 0; i--) { var p = parts[i]; p.l += dt;
      if (p.l > p.L) { parts.splice(i, 1); continue; }
      p.vy += 14 * dt; p.vx *= .985; p.x += p.vx * dt; p.y += p.vy * dt;
      var a = 1 - p.l / p.L; cx.fillStyle = p.w ? 'rgba(255,250,235,' + a + ')' : 'rgba(255,212,110,' + a + ')';
      cx.beginPath(); cx.arc(p.x, p.y, p.r * (.6 + .4 * a), 0, 6.283); cx.fill(); }
    cx.globalCompositeOperation = 'source-over';
  }

  // ---- the walk: a list of steps, each a promise. Speeds are in R per second, so the walk takes as long at any width ----
  var prev = 0, busy = true;
  (function loop(t) { var dt = prev ? Math.min(.05, (t - prev) / 1000) : 0; prev = t; dust(dt);
    if (busy || parts.length) requestAnimationFrame(loop); else cx.clearRect(0, 0, W, H); })(performance.now());
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  var SPEED = .625;                                      // R per second: one steady pace for the whole walk
  function walk(to, each) {                            // at that pace from start to stop, no easing; each(x) runs every frame
    var from = sx, ms = Math.abs(from - to) / SPEED * 1000, t0 = 0;
    santa.classList.add('is-walking');
    return new Promise(function (r) { requestAnimationFrame(function step(t) { if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / ms);
      santaAt(from + (to - from) * k); each(sx);
      if (k < 1) requestAnimationFrame(step); else { santa.classList.remove('is-walking'); r(); } }); });
  }
  function appear(k) {                                 // a gift drops out of the sack on his back onto the snow behind him
    var e = gifts[k], lift = SANTA_H * g.R * .5;
    e.classList.add('is-in');
    // the tilt goes on the drawing: on the gift's box it would also turn the translate that places it
    e.firstElementChild.animate([{ rotate: '-14deg' }, { rotate: '0deg' }], { duration: 380, easing: 'ease-out' });
    e.animate([{ translate: '0 ' + -lift + 'px', opacity: 0 }, { opacity: 1, offset: .2 }, { translate: '0 0' }],
              { duration: 380, easing: 'cubic-bezier(.5, 0, .9, .6)' })
      .finished.then(function () { var r = e.getBoundingClientRect(), hr = hero.getBoundingClientRect();
        puff(r.left - hr.left + r.width / 2, r.bottom - hr.top - 2, 8, 30, .5, 14);
        e.animate([{ translate: '0 0' }, { translate: '0 -4px' }, { translate: '0 0' }], { duration: 220, easing: 'ease-out' }); });
  }
  function open() {                                    // the lid pops, gold bursts, the card rises out of the gift and comes into focus
    var r = mid.getBoundingClientRect(), d = deal.getBoundingClientRect();
    var gx = r.left + r.width / 2, gy = r.top + r.height / 2, hr = hero.getBoundingClientRect();
    var REST = getComputedStyle(deal).transform; if (REST === 'none') REST = '';
    var dx = gx - (d.left + d.width / 2), dy = gy - (d.top + d.height / 2);
    lid.animate([{ transform: 'none' }, { transform: 'translate(-10%, -120%) rotate(-28deg)', opacity: 0 }], { duration: 520, easing: 'cubic-bezier(.22, 1, .36, 1)', fill: 'forwards' });
    puff(gx - hr.left, r.top - hr.top + 4, 70, 160, 1.1, 60);
    mid.animate([{ opacity: 1 }, { opacity: 1, offset: .5 }, { opacity: 0 }], { duration: 1100, fill: 'forwards' });
    return deal.animate([
      { opacity: 0, filter: 'blur(12px)', transform: 'translate(' + dx + 'px,' + dy + 'px) ' + REST + ' scale(.08)' },
      { opacity: .7, filter: 'blur(6px)', offset: .45 },
      { opacity: 1, filter: 'blur(0)', transform: REST || 'none' }], { duration: 750, easing: 'cubic-bezier(.22, 1, .36, 1)', fill: 'forwards' })
      .finished.then(function () { root.classList.add('bu-santa-done'); deal.getAnimations().forEach(function (an) { an.cancel(); }); });
  }

  santaAt(Math.max(1.5, (hero.clientWidth - g.cx) / g.R + SANTA_W));   // just past the right edge
  // he never stops: each gift drops from the sack as it (on his back, behind him) passes its spot, and the one under the ring opens
  var SACK = SANTA_W * .35, order = ['r2', 'r1', 'mid', 'l2', 'l1'], next = 0;
  wait(400)
    .then(function () { return walk(endX, function (x) {
      while (next < order.length && x + SACK <= +gifts[order[next]].dataset.x) {
        var k = order[next++]; appear(k);
        if (k === 'mid') setTimeout(open, 550);
      } }); })
    .then(function () { busy = false; finish(); }, function () { busy = false; finish(); });
})();
</script>
'''
k = s.rindex('</body>')
s = s[:k] + JS + s[k:]
(HERE / 'bond-utsav-winter7.html').write_text(s, encoding='utf-8')
print('wrote winter7')
