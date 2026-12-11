"""bond-utsav-winter6.html: bond-utsav-winter5.html (hand-made) plus a Santa entrance, after the user's reference video.

  1. A large gold sleigh with three galloping reindeer swoops down from the top-right corner at one steady speed,
     trailing gold dust that lingers and drifts down. It never stops: gifts are let go on the fly.
  2. Passing the right of the ring it drops a small gift that tumbles onto the snow and stays.
  3. Over the ring it lets go of the big gift: a gold wrap in the Deal of the Day card's own arched shape, black
     ribbon cross and bow, which sways down into the card's place. The bow lifts away, the wrap flares and
     dissolves in a burst of dust, and the Deal of the Day is underneath.
  4. The sleigh glides on, drops a second small gift, banks, and dives into the word "Bonds", which flares gold
     (below 1024px, where the heading stacks above the card, it flies out past the left edge instead).
About 2.5 s, once a load. Reduced motion or no script: no sleigh, the card simply stands (and after 10 s whatever
happens). Written from winter5; do not edit the page by hand.
"""
import pathlib

HERE = pathlib.Path(__file__).parent
s = (HERE / 'bond-utsav-winter5.html').read_text(encoding='utf-8')


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


# ---- the sleigh: one SVG, facing left. Three reindeer (legs in two gallop poses), reins, Santa, sack, sleigh. ----
LEGS_A = 'M18 32 L10 40 L5 39 M22 33 L15 42 L11 42 M44 32 L52 39 L57 37 M40 33 L47 42 L51 41'   # stretched
LEGS_B = 'M18 32 L16 40 L20 43 M22 33 L22 41 L26 43 M44 32 L42 40 L46 43 M40 33 L37 41 L41 43'   # tucked


def reindeer(i, x, y):
    return (f'<g transform="translate({x} {y})"><g class="bu-deer" style="--i:{i}">'
            '<path d="M14 26 C14 19 24 17 34 18 C44 18 50 21 50 27 C50 32 42 34 32 34 C22 34 14 32 14 26Z"/>'
            '<path d="M18 24 C14 18 12 12 8 9 C5 7 1 8 0 10 C-1 12 2 13 5 13 C8 14 10 18 12 25Z"/>'
            '<path d="M9 8 l4 -3 l-1 4z M50 24 l5 -3 l-2 5z"/>'
            '<path class="bu-line" d="M8 7 C7 2 9 -2 13 -4 M9 3 C11 1 14 1 16 2 M11 -1 C13 -3 15 -3 17 -2" stroke-width="1.6"/>'
            f'<path class="bu-line bu-legs-a" d="{LEGS_A}" stroke-width="2.6"/>'
            f'<path class="bu-line bu-legs-b" d="{LEGS_B}" stroke-width="2.6"/>'
            '</g></g>')


DEER = [(0, 6, 34), (1, 66, 30), (2, 126, 34)]
# the reins run through each reindeer's neck to Santa's hand
reins = ' '.join('%s %d %d' % ('M' if k == 0 else 'L', x + 16, y + 22) for k, (_, x, y) in enumerate(DEER))
SLEIGH = (
    '<svg class="bu-sleigh" viewBox="-4 -8 334 112" aria-hidden="true" focusable="false">'
    '<defs><linearGradient id="buGold" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#fff6d4"/><stop offset=".45" stop-color="#ecc964"/><stop offset="1" stop-color="#a87b25"/>'
    '</linearGradient><linearGradient id="buGoldHi" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#fffbe9"/><stop offset="1" stop-color="#f1d27a"/></linearGradient></defs>'
    f'<path class="bu-line" d="{reins} L234 64" stroke="#f1d27a" stroke-width="1.2" opacity=".85"/>'
    '<g fill="url(#buGold)" stroke="url(#buGold)" stroke-linecap="round" stroke-linejoin="round">'
    + ''.join(reindeer(*d) for d in DEER) +
    # sack, Santa, his arm holding the reins
    '<path d="M288 62 Q285 40 300 35 Q317 40 314 64Z"/><path class="bu-line" d="M294 40 l6 4 l6 -5" stroke="#8a6520" stroke-width="1.4"/>'
    '<path d="M246 76 Q242 50 263 45 Q284 47 286 76Z"/>'
    '<circle cx="263" cy="38" r="8.5" fill="url(#buGoldHi)"/>'
    '<path d="M254 40 Q255 56 263 58 Q271 56 272 40 Q263 47 254 40Z" fill="#fffbe9" stroke="none"/>'
    '<path d="M255 34 Q262 15 286 22 Q277 26 273 34Z"/>'
    '<ellipse cx="264" cy="34" rx="10" ry="3.2" fill="#fffbe9" stroke="none"/><circle cx="288" cy="22" r="3.8" fill="#fffbe9" stroke="none"/>'
    '<path class="bu-line" d="M252 58 L234 64" stroke-width="5"/>'
    # the sleigh: body, trim, struts, runner with its front curl
    '<path d="M200 72 Q196 56 208 54 L214 62 Q218 75 232 75 H296 Q306 75 310 60 L316 42 Q325 42 325 51 Q323 89 296 91 H222 Q204 91 200 72Z"/>'
    '<path class="bu-line" d="M220 83 H300" stroke="#8a6520" stroke-width="1.2"/>'
    '<path class="bu-line" d="M226 91 V100 M292 91 V100" stroke-width="2.4"/>'
    '<path class="bu-line" d="M186 100 H302 Q320 100 322 90 M186 100 Q171 100 173 90 Q175 82 184 86" stroke-width="3"/>'
    '</g></svg>')

SMALL_GIFT = ('<svg viewBox="0 0 40 44" aria-hidden="true" focusable="false"><rect x="4" y="17" width="32" height="25" rx="2.5" fill="url(#buGold)"/>'
              '<rect x="17.5" y="17" width="5" height="25" fill="#1d1810"/><rect x="2" y="11" width="36" height="8" rx="2" fill="url(#buGold)"/>'
              '<rect x="17.5" y="11" width="5" height="8" fill="#1d1810"/>'
              '<path d="M20 11 q-10 -10 -12 -2 q2 5 12 2z M20 11 q10 -10 12 -2 q-2 5 -12 2z" fill="none" stroke="#f1d27a" stroke-width="2.2"/></svg>')

BOW = ('<svg class="bu-bow" viewBox="0 0 120 64" aria-hidden="true" focusable="false">'
       '<path d="M60 40 C40 10 8 6 10 30 C12 48 40 46 60 40Z M60 40 C80 10 112 6 110 30 C108 48 80 46 60 40Z" fill="url(#buGold)" stroke="#9c7224" stroke-width="1.5"/>'
       '<path d="M60 40 L44 62 M60 40 L76 62" stroke="#ecc964" stroke-width="7" stroke-linecap="round"/>'
       '<ellipse cx="60" cy="40" rx="9" ry="8" fill="#f1d27a" stroke="#9c7224" stroke-width="1.5"/></svg>')

rep('<!-- WINTER5: a copy of bond-utsav-winter2.html with a calmer scene: three pines, less glitter, a fainter reflection. -->',
    '<!-- WINTER6: written by pages/_utsav_winter6.py from bond-utsav-winter5.html; do not edit by hand. A gold Santa\n'
    '     sleigh glides in from the right, lowers the Deal of the Day wrapped as a gift, and dives into "Bonds". -->')
a = '<section class="bond-utsav-hero" aria-labelledby="bond-utsav-hero-title">'
rep(a, a + '<canvas class="bu-dust" aria-hidden="true"></canvas>' + SLEIGH + '<template id="bu-small-gift">' + SMALL_GIFT + '</template>')
rep('class="bu-hero-title">Bonds beating inflation</p>', 'class="bu-hero-title"><span class="bu-word">Bonds</span> beating inflation</p>')
# the wrap and bow live inside the card, so they travel with it
i = s.index('<article class="bond-utsav-deal"')
j = s.index('</article>', i)
s = s[:j] + '<div class="bu-wrap" aria-hidden="true"></div>' + BOW + s[j:]

CSS = '''<style id="bu-santa-css">
  /* WINTER6: Santa's entrance (script at the end of <body>). The hero makes its children relative: these are layers. */
  .bond-utsav-hero > .bu-dust, .bond-utsav-hero > .bu-sleigh, .bond-utsav-hero > .bu-small-gift {
    position: absolute; left: 0; top: 0; pointer-events: none; }
  .bond-utsav-hero > .bu-dust { z-index: 6; width: 100%; height: 100%; }
  .bond-utsav-hero > .bu-sleigh { z-index: 7; width: clamp(260px, 27vw, 390px); height: auto; opacity: 0; transform-origin: 50% 60%;
    filter: drop-shadow(0 0 14px rgb(255 214 110 / .55)) drop-shadow(0 8px 18px rgb(0 0 0 / .5)); will-change: transform, opacity; }
  .bond-utsav-hero > .bu-small-gift { z-index: 6; width: 30px; height: auto; filter: drop-shadow(0 0 8px rgb(255 214 110 / .5)); }
  .bu-line { fill: none; }
  /* the gallop: two leg poses swap, and each reindeer rises and falls a beat apart (smoothly, no jerk) */
  .bu-legs-b { opacity: 0; }
  .bu-flying .bu-legs-a { animation: bu-legs .4s steps(1) infinite; }
  .bu-flying .bu-legs-b { animation: bu-legs .4s steps(1) infinite reverse; }
  .bu-flying .bu-deer { animation: bu-bob .8s ease-in-out infinite alternate; animation-delay: calc(var(--i) * -.27s); }
  @keyframes bu-legs { 0% { opacity: 1; } 50% { opacity: 0; } }
  @keyframes bu-bob { from { transform: translateY(-1.5px); } to { transform: translateY(1.5px); } }

  /* the gift wrap: the card's own arch, gold, a black ribbon cross, a bow on top */
  .bu-wrap, .bu-bow { display: none; }
  .bu-gifting .bu-wrap { display: block; position: absolute; inset: -2px; z-index: 5; overflow: hidden;
    border-radius: 50% 50% 22px 22px / 104px 104px 22px 22px;
    background: radial-gradient(60% 40% at 35% 18%, rgb(255 251 233 / .75), transparent 70%),
                linear-gradient(155deg, #fdf0c2 0%, #ecc964 32%, #c99a36 72%, #9c7224 100%);
    box-shadow: inset 0 2px 0 rgb(255 255 255 / .6), inset 0 -12px 26px rgb(90 60 10 / .35), 0 0 46px rgb(255 214 110 / .45); }
  .bu-gifting .bu-wrap::before, .bu-gifting .bu-wrap::after { content: ""; position: absolute; }
  .bu-gifting .bu-wrap::before { top: 0; bottom: 0; left: 50%; width: 26px; margin-left: -13px;
    background: linear-gradient(90deg, #3a2e18, #14110b 28%, #14110b 72%, #3a2e18); }
  .bu-gifting .bu-wrap::after { left: 0; right: 0; top: 46%; height: 26px;
    background: linear-gradient(180deg, #3a2e18, #14110b 28%, #14110b 72%, #3a2e18); }
  .bu-gifting .bu-bow { display: block; position: absolute; z-index: 6; left: 50%; top: -34px; width: 104px; height: auto; margin-left: -52px;
    filter: drop-shadow(0 0 10px rgb(255 214 110 / .5)); }
  .bu-gifting .bond-utsav-deal__badge { opacity: 0; }
  .bond-utsav-deal__badge { transition: opacity .5s ease; }

  .bu-word.is-lit { animation: bu-lit 1.2s ease-out; }
  @keyframes bu-lit { 0% { text-shadow: none; } 30% { text-shadow: 0 0 20px rgb(255 213 107 / .95), 0 0 44px rgb(255 213 107 / .55); } 100% { text-shadow: none; } }

  /* the card waits for its delivery; without script, under reduced motion or after 10 s it simply stands */
  .bu-js:not(.bu-santa-done) .bu-hero-art .bond-utsav-deal { opacity: 0; }
  @media (max-width: 767px) { .bond-utsav-hero > .bu-sleigh { width: 220px; } .bond-utsav-hero > .bu-small-gift { width: 24px; }
    .bu-gifting .bu-bow { width: 84px; margin-left: -42px; top: -28px; } }
  @media (prefers-reduced-motion: reduce) { .bu-js .bu-hero-art .bond-utsav-deal { opacity: 1; } }
</style>
<script>document.documentElement.classList.add('bu-js');setTimeout(function(){document.documentElement.classList.add('bu-santa-done')},10000)</script>
'''
rep('</head>', CSS + '</head>')

JS = r'''<script>
// WINTER6: the delivery. Everything is placed from the live layout, so it works at any width.
(function () {
  var root = document.documentElement, hero = document.querySelector('.bond-utsav-hero');
  var sl = hero && hero.querySelector('.bu-sleigh'), cv = hero && hero.querySelector('.bu-dust');
  var deal = hero && hero.querySelector('.bond-utsav-deal'), word = hero && hero.querySelector('.bu-word');
  var bow = deal && deal.querySelector('.bu-bow'), wrap = deal && deal.querySelector('.bu-wrap'), tpl = document.getElementById('bu-small-gift');
  function stand() { root.classList.add('bu-santa-done'); if (hero) hero.classList.remove('bu-gifting'); }
  if (!sl || !cv || !deal || !word || !bow || !wrap || !tpl || !deal.animate || matchMedia('(prefers-reduced-motion: reduce)').matches) { stand(); return; }

  var hr = hero.getBoundingClientRect();
  function box(el) { var r = el.getBoundingClientRect(); return { x: r.left - hr.left, y: r.top - hr.top, w: r.width, h: r.height }; }
  var W = hero.clientWidth, H = hero.clientHeight, D = box(deal), B = box(word), S = box(sl), sw = S.w, sh = S.h;
  var dcx = D.x + D.w / 2, dcy = D.y + D.h / 2, ground = D.y + D.h + 22, phone = W < 768, stacked = W < 1024;   // below 1024 the heading stacks above the card (the winter CSS)   // the scene's horizon (its layout(): the card's bottom + 22)
  // the scene's pines and gift piles, from its layout(): ring radius R, piles at the first pine each side, sizes in u
  var R = Math.max(150, Math.min(D.h * 1.02, W * .46, 280)), u = R / 280, pileL = dcx - .86 * R, pileR = dcx + .84 * R;
  var IN = 'cubic-bezier(.22, 1, .36, 1)', REST = getComputedStyle(deal).transform;   // the live CSS rests the card at translateY(24px) scale(.88): the gift lands exactly there, so nothing resizes when it opens
  if (REST === 'none') REST = '';

  // ---- dust: a particle canvas over the hero ----
  var dpr = Math.min(devicePixelRatio || 1, 2), cx = cv.getContext('2d'), parts = [];
  cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cx.setTransform(dpr, 0, 0, dpr, 0, 0);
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

  // ---- the flight path, for the sleigh's top-left corner: one swoop. Down from above the top-right corner to a low
  // point over the card, level there as the gift is let go, then up and over into "Bonds". Two cubics that meet with
  // the same (level) heading, sampled once and walked at ONE steady speed, so there is no kink, stop or lurch. ----
  var low = phone ? D.y - sh * .45 : D.y - sh * .7;
  // stacked (phones, tablets), the heading sits above the card, so the sleigh does not turn back up into it: it rises gently out past the left edge
  var A = box(deal.closest('.bu-hero-art') || deal), P0 = { x: Math.min(W + 20, A.x + A.w + 140), y: -sh - 20 },   // the screen's edge up to 1440; wider, as far out as at 1440, so the speed holds
      P1 = { x: dcx - sw * .62, y: low },
      P2 = stacked ? { x: -sw - 30, y: low - sh * .9 } : { x: B.x + B.w / 2 - sw / 2, y: B.y + B.h / 2 - sh / 2 };
  var inR = (P0.x - P1.x) * .5, outR = Math.max(60, (P1.x - P2.x) * .4);
  var A1 = { x: P0.x - inR * .3, y: P0.y + (P1.y - P0.y) * .7 }, A2 = { x: P1.x + inR, y: P1.y };     // falls, then levels out
  var C1 = { x: P1.x - outR, y: P1.y }, C2 = stacked ? { x: P2.x + sw * .6, y: P2.y + sh * .25 } : { x: P2.x + 110, y: Math.min(P2.y, P1.y) - 110 };  // rises, then dives
  function bez(a0, a1, a2, a3, v) { var m = 1 - v; return { x: m*m*m*a0.x + 3*m*m*v*a1.x + 3*m*v*v*a2.x + v*v*v*a3.x, y: m*m*m*a0.y + 3*m*m*v*a1.y + 3*m*v*v*a2.y + v*v*v*a3.y }; }
  var pts = [], lens = [0];
  for (var k = 0; k <= 60; k++) pts.push(bez(P0, A1, A2, P1, k / 60));
  for (k = 1; k <= 90; k++) pts.push(bez(P1, C1, C2, P2, k / 90));
  for (k = 1; k < pts.length; k++) lens.push(lens[k - 1] + Math.hypot(pts[k].x - pts[k - 1].x, pts[k].y - pts[k - 1].y));
  var total = lens[lens.length - 1], glide = lens[60];
  function at(d) {                                     // the point and heading at distance d along the path
    var lo = 0, hi = lens.length - 1; while (hi - lo > 1) { var mid = (lo + hi) >> 1; if (lens[mid] < d) lo = mid; else hi = mid; }
    var f = (d - lens[lo]) / ((lens[hi] - lens[lo]) || 1), a = pts[lo], b = pts[hi];
    return { x: a.x + (b.x - a.x) * f, y: a.y + (b.y - a.y) * f, ang: Math.atan2(b.y - a.y, a.x - b.x) * 57.3 };
  }
  var SPEED = total / (phone ? 2200 : 2500);           // px per ms: unhurried and constant, as in the reference
  var start = 0, prev = 0, released = false, dropped = [false, false], ang = Math.max(-18, Math.min(18, at(0).ang));

  // a small gift falls from the sack and lands beside a pile, a pile's own gap from its outer gift
  function smallGift(x, y, tx) {
    var g = tpl.content.firstElementChild.cloneNode(true), gw = 28 * u;    // its box is 22u wide, like the scene's gifts
    g.setAttribute('class', 'bu-small-gift'); g.style.width = gw + 'px'; hero.appendChild(g);
    var gx = tx - gw / 2, gy = ground + 2 - gw * 1.05;
    var tf = function (X, Y, r) { return 'translate(' + X + 'px,' + Y + 'px) rotate(' + r + 'deg)'; };
    g.animate([{ transform: tf(x, y, -20), opacity: 0 }, { opacity: 1, offset: .1 }, { transform: tf(gx, gy, 340) }],
      { duration: 1300, easing: 'cubic-bezier(.45, 0, .85, .55)', fill: 'forwards' })
      .finished.then(function () { puff(tx, ground - 2, 14, 40, .7, 20);
        g.animate([{ transform: tf(gx, gy, 340) }, { transform: tf(gx, gy - 8, 352) }, { transform: tf(gx, gy, 360) }], { duration: 360, easing: IN, fill: 'forwards' }); });
  }

  // the big gift: the card itself, wrapped, lowered from the sleigh into its place, then unwrapped
  function deliver(x, y) {
    hero.classList.add('bu-gifting');
    var dx = x - dcx, dy = y - dcy;
    deal.animate([
      { opacity: 0, transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.14) rotate(-10deg)' },
      { opacity: 1, offset: .1 },
      { transform: 'translate(' + dx * .4 + 'px,' + dy * .35 + 'px) scale(.56) rotate(6deg)', offset: .5 },
      { transform: REST + ' translate(0,-8px) scale(1.02) rotate(-2deg)', offset: .82 },
      { opacity: 1, transform: REST || 'none' }], { duration: 900, easing: 'cubic-bezier(.33, 0, .2, 1)', fill: 'forwards' })
    .finished.then(function () {
      // unwrap: the bow lifts off, the wrap flares and dissolves into dust
      bow.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateY(-70px) rotate(24deg) scale(1.15)', opacity: 0 }], { duration: 450, easing: IN, fill: 'forwards' });
      for (var n = 0; n < 6; n++) puff(D.x + D.w * (n + .5) / 6, D.y + D.h * (.2 + .6 * Math.random()), 16, 120, 1.2, 30);
      return wrap.animate([{ opacity: 1, filter: 'brightness(1)' }, { opacity: 1, filter: 'brightness(1.6)', offset: .3 }, { opacity: 0, filter: 'brightness(1.9)', transform: 'scale(1.05)' }],
        { duration: 450, easing: IN, fill: 'forwards' }).finished;
    }).then(function () { hero.classList.remove('bu-gifting'); root.classList.add('bu-santa-done');
      [deal, bow, wrap].forEach(function (e) { e.getAnimations().forEach(function (an) { an.cancel(); }); }); }, stand);
  }

  function frame(t) {
    if (!start) { start = prev = t; }
    var dt = Math.min(.05, (t - prev) / 1000); prev = t;
    var d = Math.min(total, (t - start) * SPEED), p = at(d), left = total - d, s = 1, o = 1;
    // the sleigh follows its path's slope, eased, so it banks smoothly from the descent into the glide and the dive
    ang += (Math.max(-18, Math.min(18, p.ang)) - ang) * Math.min(1, dt * 4);
    if (!stacked && left < 220) { s = .06 + .94 * left / 220; }                    // shrinks into the word over the last stretch
    if (!stacked && left < 90) { o = left / 90; }
    sl.style.transform = 'translate(' + p.x + 'px,' + p.y + 'px) rotate(' + (-ang).toFixed(2) + 'deg) scale(' + s.toFixed(3) + ')';
    sl.style.opacity = o;
    var sack = { x: p.x + sw * (.5 + .36 * s), y: p.y + sh * (.5 + .06 * s) };
    // gifts are let go as the sleigh passes, without it slowing at all
    if (!dropped[0] && !phone && sack.x < D.x + D.w + 150 && sack.x > D.x + D.w + 40) { dropped[0] = true; smallGift(sack.x, sack.y, pileR - 52 * u); }   // left of the green gift
    if (!released && sack.x < dcx + 10) { released = true; deliver(sack.x, sack.y); }
    if (!dropped[1] && !phone && d > glide && (sack.x < pileL + 60 || d > glide + (total - glide) * .3)) { dropped[1] = true; smallGift(sack.x, sack.y, pileL - 58 * u); }   // left of the gold gift
    if (o > .05) puff(p.x + sw * (.5 + .44 * s), p.y + sh * (.5 + .1 * s), 5, 22, 1.6, 4);   // dust off the runners
    dust(dt);
    if (d < total) return requestAnimationFrame(frame);
    // "Bonds" takes him in
    sl.style.opacity = 0; hero.classList.remove('bu-flying');
    if (!stacked) { puff(B.x + B.w / 2, B.y + B.h / 2, 60, 150, 1.1, 20); word.classList.add('is-lit'); }
    (function fade(t2) { var dd = Math.min(.05, (t2 - prev) / 1000); prev = t2; dust(dd);
      if (parts.length) requestAnimationFrame(fade); else cx.clearRect(0, 0, W, H); })(performance.now());
  }
  hero.classList.add('bu-flying');
  requestAnimationFrame(frame);
})();
</script>
'''
k = s.rindex('</body>')
s = s[:k] + JS + s[k:]
(HERE / 'bond-utsav-winter6.html').write_text(s, encoding='utf-8')
print('wrote winter6')
