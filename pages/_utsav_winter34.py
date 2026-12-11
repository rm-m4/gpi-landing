"""bond-utsav-winter3.html and bond-utsav-winter4.html, from bond-utsav-winter2.html (hand-made).

Both add an inflation intro to the hero's right column before the Deal of the Day card lands.
  winter3: the user's script. Three price tags tick up, a scared man, "Here come Bonds", the card smashes
           the red inflation line. About 8 s, plays on every visit.
  winter4: the marketing recommendations. One grocery receipt whose total climbs, a worried man who ends
           relieved, the card freezes the line into ice that falls as snow. About 4.5 s, first visit only;
           left-column copy changed too.
Prices are illustrative and marked so. Skip (or Esc) jumps to the end, Replay plays it again, reduced
motion opens on the end state, and without script the hero is winter2's.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
BASE = (HERE / 'bond-utsav-winter2.html').read_text(encoding='utf-8')
DEAL_URL = 'https://goldenpi.com/bonds/earlysalary-services-bonds/INE01YL07466'


def rep(s, a, b):
    assert s.count(a) == 1, a[:80]
    return s.replace(a, b)


# the man: a gold line figure. Brows and mouth swap between worried and relieved; hands go to his face when scared.
MAN = '''<g class="bu-man" transform="translate(34 250) scale(1.15)">
  <ellipse class="bu-man__shadow" cx="0" cy="118" rx="30" ry="5"/>
  <circle class="bu-man__head" cx="0" cy="0" r="17"/>
  <circle cx="-6" cy="-2" r="1.8" class="bu-man__eye"/><circle cx="6" cy="-2" r="1.8" class="bu-man__eye"/>
  <path class="bu-man__brow bu-man--worried" d="M-11 -9 L-3 -6 M11 -9 L3 -6"/>
  <path class="bu-man__mouth bu-man--worried" d="M-6 9 Q0 4 6 9"/>
  <path class="bu-man__mouth bu-man--relieved" d="M-7 6 Q0 13 7 6"/>
  <path class="bu-man__sweat bu-man--worried" d="M22 -12 q4 7 0 10 q-4 -3 0 -10z"/>
  <path class="bu-man__line" d="M0 17 L0 72 M0 72 L-15 116 M0 72 L15 116"/>
  <path class="bu-man__line bu-man--worried" d="M0 30 L-16 14 L-10 2 M0 30 L16 14 L10 2"/>
  <path class="bu-man__line bu-man--relieved" d="M0 30 L-20 58 M0 30 L22 10 L30 -6"/>
</g>'''

# the red inflation line, in four pieces so it can break apart; each piece carries where it flies
LINE = '''<g class="bu-infl">
  <path class="bu-infl__seg" style="--i:0;--tx:-60px;--ty:90px;--r:-40deg" d="M24 392 L110 344 L138 356 L176 330"/>
  <path class="bu-infl__seg" style="--i:1;--tx:-20px;--ty:130px;--r:35deg" d="M176 330 L250 262 L276 274"/>
  <path class="bu-infl__seg" style="--i:2;--tx:40px;--ty:120px;--r:-30deg" d="M276 274 L360 176 L386 188"/>
  <path class="bu-infl__seg" style="--i:3;--tx:80px;--ty:70px;--r:50deg" d="M386 188 L452 72 M436 78 L454 68 L456 90"/>
</g>
<path class="bu-steady" d="M24 300 L456 300"/>
<circle class="bu-burst" cx="240" cy="250" r="40"/>'''

V = {
    'winter3': dict(
        title='Bond Utsav winter 3: the user\'s inflation intro (price tags, scared man, deal smashes inflation)',
        times=[0, 2500, 4000, 5500, 7000], hit=380, once=False, mode='smash',
        caps=['Prices keep rising', 'Your savings lose value every year', 'Here come Bonds: fixed returns up to 14%', ''],
        prices='''<ul class="bu-tags">
  <li class="bu-tag"><span>Egg</span><b data-from="6" data-to="8" data-unit="">₹6</b></li>
  <li class="bu-tag"><span>Milk, 1 L</span><b data-from="56" data-to="68" data-unit="">₹56</b></li>
  <li class="bu-tag"><span>Atta, 1 kg</span><b data-from="38" data-to="48" data-unit="">₹38</b></li>
</ul>''',
        copy=None,
    ),
    'winter4': dict(
        title='Bond Utsav winter 4: inflation intro with the marketing recommendations (receipt, freeze, relief, new copy)',
        times=[0, 1200, 2200, 3300, 4600], hit=420, once=True, mode='freeze',
        caps=["Prices don't take a winter break.", 'Is your money keeping up?', 'Lock in fixed returns up to 14%*', ''],
        prices='''<div class="bu-receipt">
  <p class="bu-receipt__head">Monthly groceries</p>
  <p class="bu-receipt__row"><span>Eggs, 30</span><b data-from="180" data-to="240">₹180</b></p>
  <p class="bu-receipt__row"><span>Milk, 30 L</span><b data-from="1680" data-to="2040">₹1,680</b></p>
  <p class="bu-receipt__row"><span>Atta, 10 kg</span><b data-from="380" data-to="480">₹380</b></p>
  <p class="bu-receipt__row bu-receipt__total"><span>Total</span><b data-from="2240" data-to="2760">₹2,240</b></p>
</div>''',
        copy=dict(heading='Let your money outpace rising prices*', cta='View today\'s deal', href=DEAL_URL),
    ),
}

CSS = '''<style id="bu-intro-css">
  /* INTRO: plays in the right column before the Deal of the Day lands (see _utsav_winter34.py) */
  .bu-intro { position: absolute; inset: 0; z-index: 3; pointer-events: none; opacity: 0; visibility: hidden;
    transition: opacity .6s ease, visibility 0s linear .6s; }
  .bu-intro-on .bu-intro { opacity: 1; visibility: visible; transition: none; }
  .bu-intro svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
  .bu-intro-on:not(.bu-b3) .bu-winter-scene { opacity: 0; }
  .bu-winter-scene { transition: opacity 1s ease; }
  .bu-hero-art .bond-utsav-deal { transition: opacity .5s ease, transform .6s cubic-bezier(.34, 1.56, .64, 1); }
  .bu-intro-on:not(.bu-b4) .bu-hero-art .bond-utsav-deal { opacity: 0; transform: translateY(-120px) scale(.92); }

  /* the red line draws piece by piece, then breaks */
  .bu-infl__seg { fill: none; stroke: #ff5a4f; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round;
    stroke-dasharray: 260; stroke-dashoffset: 260; filter: drop-shadow(0 0 6px rgb(255 90 79 / .6));
    transform-box: fill-box; transform-origin: center;
    transition: stroke-dashoffset .5s linear calc(var(--i) * .45s), stroke .35s ease, filter .35s ease,
                transform .8s cubic-bezier(.4, 0, .9, .6), opacity .8s ease; }
  .bu-b1 .bu-infl__seg { stroke-dashoffset: 0; }
  .bu-steady { fill: none; stroke: #e9c66a; stroke-width: 3; stroke-dasharray: 440; stroke-dashoffset: 440; opacity: .9;
    filter: drop-shadow(0 0 6px rgb(233 198 106 / .7)); transition: stroke-dashoffset .9s ease, opacity .5s ease; }
  .bu-b3 .bu-steady { stroke-dashoffset: 0; }
  .bu-hit .bu-steady { opacity: 0; }
  .bu-burst { fill: none; stroke: #ffe39a; stroke-width: 3; opacity: 0; transform-box: fill-box; transform-origin: center; }
  .bu-hit .bu-burst { animation: bu-burst .7s ease-out forwards; }
  @keyframes bu-burst { from { opacity: 1; transform: scale(.2); } to { opacity: 0; transform: scale(4); } }
  [data-intro="smash"].bu-hit .bu-infl__seg { transform: translate(var(--tx), var(--ty)) rotate(var(--r)); opacity: 0; transition-delay: 0s; }
  /* freeze: the line frosts to ice, then drops like icicles */
  [data-intro="freeze"].bu-frost .bu-infl__seg { stroke: #d6ecff; filter: drop-shadow(0 0 8px rgb(190 225 255 / .9)); transition-delay: 0s; }
  [data-intro="freeze"].bu-hit .bu-infl__seg { transform: translateY(320px) rotate(calc(var(--r) / 3)); opacity: 0; transition-delay: calc(var(--i) * .06s); }

  /* the man */
  .bu-man { opacity: 0; transition: opacity .5s ease; }
  .bu-b2 .bu-man { opacity: 1; }
  .bu-man__head { fill: #0b0b0b; stroke: #e9c66a; stroke-width: 3; }
  .bu-man__eye { fill: #e9c66a; }
  .bu-man__line, .bu-man__brow, .bu-man__mouth { fill: none; stroke: #e9c66a; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
  .bu-man__brow, .bu-man__mouth { stroke-width: 2; }
  .bu-man__sweat { fill: #bfe0ff; }
  .bu-man__shadow { fill: rgb(233 198 106 / .18); }
  .bu-man--relieved { display: none; }
  .bu-hit .bu-man--relieved { display: inline; }
  .bu-hit .bu-man--worried { display: none; }
  .bu-b2:not(.bu-hit) .bu-man > :not(.bu-man__shadow) { animation: bu-shake var(--shake, .18s) ease-in-out infinite alternate; }
  [data-intro="freeze"] { --shake: .9s; }
  @keyframes bu-shake { from { transform: translateX(-1.5px); } to { transform: translateX(1.5px); } }

  /* price tags (winter3) and receipt (winter4) */
  .bu-tags, .bu-receipt { position: absolute; top: 8%; right: 2%; margin: 0; padding: 0; list-style: none;
    transition: opacity .6s ease, transform .9s cubic-bezier(.4, 0, .9, .6); opacity: 0; transform: translateY(-8px); }
  .bu-b1 .bu-tags, .bu-b1 .bu-receipt { opacity: 1; transform: none; }
  .bu-hit .bu-tags, .bu-hit .bu-receipt { opacity: 0; transform: translateY(160px) rotate(8deg); }
  .bu-tag { display: flex; justify-content: space-between; gap: 18px; min-width: 168px; margin-bottom: 10px; padding: 10px 14px;
    border: 1px solid rgb(220 235 255 / .25); border-radius: 12px; background: rgb(255 255 255 / .06);
    -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); color: #e8eef8; font-size: 14px; }
  .bu-tag b, .bu-receipt b { color: #ff7a70; font-variant-numeric: tabular-nums; }
  .bu-tag b.is-up::after, .bu-receipt b.is-up::after { content: " ▲"; font-size: .7em; }
  .bu-receipt { width: 200px; padding: 14px 16px 16px; background: #f6f1e4; color: #2a241a; border-radius: 4px;
    box-shadow: 0 18px 40px rgb(0 0 0 / .5); font-size: 13px; transform-origin: top center;
    -webkit-mask-image: linear-gradient(#000 92%, transparent); mask-image: linear-gradient(#000 92%, transparent); }
  .bu-receipt__head { margin: 0 0 8px; font-weight: 700; text-align: center; letter-spacing: .04em; border-bottom: 1px dashed #b9ad92; padding-bottom: 8px; }
  .bu-receipt__row { display: flex; justify-content: space-between; margin: 6px 0; }
  .bu-receipt__row b { color: #c0392b; }
  .bu-receipt__total { border-top: 1px dashed #b9ad92; padding-top: 8px; font-weight: 700; font-size: 15px; }
  .bu-illus { position: absolute; top: calc(8% - 22px); right: 2%; margin: 0; font-size: 11px; letter-spacing: .08em;
    text-transform: uppercase; color: rgb(232 238 248 / .55); opacity: 0; transition: opacity .4s ease; }
  .bu-b1 .bu-illus { opacity: 1; } .bu-hit .bu-illus { opacity: 0; }

  /* caption, and the skip / replay controls */
  .bu-intro-cap { position: absolute; left: 0; right: 0; bottom: 4%; margin: 0; text-align: center; color: #f4e9c8;
    font-size: clamp(16px, 1.6vw, 20px); font-weight: 700; text-shadow: 0 2px 14px rgb(0 0 0 / .8); transition: opacity .25s ease; }
  .bu-intro-cap.is-swap { opacity: 0; }
  .bu-intro-ctl { position: absolute; right: 0; bottom: 0; z-index: 4; padding: 6px 12px; border: 1px solid rgb(233 198 106 / .4);
    border-radius: 999px; background: rgb(0 0 0 / .4); color: #e9c66a; font-size: 13px; cursor: pointer; }
  .bu-intro-ctl:hover { background: rgb(233 198 106 / .12); }
  .bu-intro-ctl:focus-visible { outline: 2px solid #f4e9c8; outline-offset: 2px; }
  .bu-intro-ctl[hidden] { display: none; }
  @media (max-width: 767px) { .bu-tags, .bu-receipt { transform-origin: top right; scale: .82; } .bu-illus { top: calc(8% - 18px); }
    .bu-intro-cap { bottom: 15%; padding: 0 8px; } .bu-intro-ctl { bottom: 16px; } }
  /* winter4's longer heading: a size down, and a wider column so it sets in three lines */
  [data-intro="freeze"] .bu-hero-title { font-size: clamp(44px, 5vw, 68px); }
  @media (min-width: 1024px) { [data-intro="freeze"] > .bond-utsav-hero__copy { max-width: 38rem; } }
</style>
'''

JS = r'''<script>
// INTRO: the beats are classes on the hero (bu-b1..bu-b4, bu-frost, bu-hit); CSS does the motion.
(function () {
  var C = __CFG__;
  var hero = document.querySelector('.bond-utsav-hero'), intro = hero && hero.querySelector('.bu-intro');
  if (!intro) return;
  var cap = intro.querySelector('.bu-intro-cap'), skip = hero.querySelector('.bu-intro-skip'), again = hero.querySelector('.bu-intro-replay');
  var nums = [].slice.call(intro.querySelectorAll('b[data-from]')), timers = [], raf = 0;
  var B = ['bu-b1', 'bu-b2', 'bu-b3', 'bu-b4', 'bu-frost', 'bu-hit'];
  function rs(n) { return '₹' + Math.round(n).toLocaleString('en-IN'); }
  function later(ms, f) { timers.push(setTimeout(f, ms)); }
  function caption(t) { cap.classList.add('is-swap'); later(220, function () { cap.textContent = t; cap.classList.remove('is-swap'); }); }
  function prices(on) {
    cancelAnimationFrame(raf);
    nums.forEach(function (b) { b.textContent = rs(on ? b.dataset.from : b.dataset.to); b.classList.toggle('is-up', !on); });
    if (!on) return;
    var t0 = 0, dur = C.times[3] - C.times[1];
    (function step(t) { t0 = t0 || t; var k = Math.min(1, (t - t0) / dur), e = k * k * (3 - 2 * k);
      nums.forEach(function (b) { b.textContent = rs(+b.dataset.from + (b.dataset.to - b.dataset.from) * e); b.classList.add('is-up'); });
      if (k < 1) raf = requestAnimationFrame(step); })(performance.now());
  }
  function end() {
    timers.forEach(clearTimeout); timers = []; cancelAnimationFrame(raf);
    hero.classList.add('bu-b4', 'bu-hit'); hero.classList.remove('bu-intro-on');
    later(650, function () { B.forEach(function (c) { hero.classList.remove(c); }); prices(false); });
    skip.hidden = true; again.hidden = false;
  }
  function play() {
    timers.forEach(clearTimeout); timers = [];
    B.forEach(function (c) { hero.classList.remove(c); }); prices(false);
    nums.forEach(function (b) { b.textContent = rs(b.dataset.from); b.classList.remove('is-up'); });
    cap.textContent = ''; hero.classList.add('bu-intro-on'); void hero.offsetWidth;
    skip.hidden = false; again.hidden = true;
    C.times.slice(0, 4).forEach(function (t, i) { later(t + 60, function () { hero.classList.add(B[i]); caption(C.caps[i]); if (i === 0) prices(true); }); });
    if (C.mode === 'freeze') later(C.times[3] + 120, function () { hero.classList.add('bu-frost'); });
    later(C.times[3] + C.hit, function () { hero.classList.add('bu-hit'); });
    later(C.times[4], end);
  }
  skip.addEventListener('click', end);
  again.addEventListener('click', play);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && hero.classList.contains('bu-intro-on')) end(); });
  var seen = false; try { seen = C.once && localStorage.getItem('bu-intro-' + C.mode) === '1'; } catch (e) {}
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || seen) { skip.hidden = true; again.hidden = false; return; }
  try { if (C.once) localStorage.setItem('bu-intro-' + C.mode, '1'); } catch (e) {}
  play();
})();
</script>
'''

for name, v in V.items():
    s = BASE
    s = s.replace('<!-- WINTER: the first fold', '<!-- %s: winter2 plus an inflation intro in the hero, written by pages/_utsav_winter34.py; do not edit by hand. -->\n<!-- WINTER: the first fold' % name.upper(), 1)
    s = rep(s, '<section class="bond-utsav-hero"', '<section class="bond-utsav-hero" data-intro="%s"' % v['mode'])
    intro = ('<div class="bu-intro" aria-hidden="true"><svg viewBox="0 0 480 440" preserveAspectRatio="xMidYMid meet">%s%s</svg>'
             '<p class="bu-illus">Illustrative prices</p>%s<p class="bu-intro-cap"></p></div>'
             '<button class="bu-intro-ctl bu-intro-skip" type="button" hidden>Skip</button>'
             '<button class="bu-intro-ctl bu-intro-replay" type="button" hidden>Replay</button>') % (LINE, MAN, v['prices'])
    s = rep(s, '<div class="bu-hero-art">', '<div class="bu-hero-art">' + intro)
    if v['copy']:
        c = v['copy']
        s = rep(s, '<p id="bond-utsav-hero-title" class="bu-hero-title">Bonds beating inflation</p>',
                '<p id="bond-utsav-hero-title" class="bu-hero-title">%s</p>' % c['heading'])
        s = rep(s, '<a class="bu-hero-cta" href="https://goldenpi.com/sign-up">Start investing</a>',
                '<a class="bu-hero-cta" href="%s">%s</a>' % (c['href'], c['cta']))
        s = rep(s, '<!-- COPY: eyebrow, heading and CTA label set by the user 2026-12-11; the CTA keeps the live sign-up URL -->',
                '<!-- COPY: marketing recommendations (2026-12-11), not captured copy: heading and CTA need GoldenPi compliance sign-off, '
                'and the * needs their disclaimer. The CTA goes to the Deal of the Day. -->')
    # the ring is placed from the card's layout box, so the card's drop-in transform cannot move it
    s = rep(s, "    var d = (deal || art).getBoundingClientRect();\n    var cx = d.left - hr.left + d.width / 2, hy = d.bottom - hr.top + 22;",
            "    var el = deal || art, ox = 0, oy = 0; for (var e = el; e && e !== hero; e = e.offsetParent) { ox += e.offsetLeft; oy += e.offsetTop; }\n"
            "    var d = { width: el.offsetWidth, height: el.offsetHeight };\n"
            "    var cx = ox + d.width / 2, hy = oy + d.height + 22;")
    s = rep(s, '</head>', CSS + '</head>')
    cfg = {k: v[k] for k in ('times', 'hit', 'once', 'mode', 'caps')}
    k = s.rindex('</body>')
    s = s[:k] + JS.replace('__CFG__', json.dumps(cfg, ensure_ascii=False)) + s[k:]
    (HERE / ('bond-utsav-%s.html' % name)).write_text(s, encoding='utf-8')
    print('wrote', name)

# list both on all-pages, after winter2
ap = HERE / 'all-pages.html'
t = ap.read_text(encoding='utf-8')
anchor = '<span>bond-utsav-winter2.html</span></a></li>'
for name in ('winter4', 'winter3'):
    if 'bond-utsav-%s.html' % name not in t:
        t = rep(t, anchor, anchor + '\n    <li><a href="bond-utsav-%s.html"><strong>%s</strong><span>bond-utsav-%s.html</span></a></li>' % (name, V[name]['title'], name))
ap.write_text(t, encoding='utf-8')
