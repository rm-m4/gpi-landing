#!/usr/bin/env python3
"""bond-utsav-winter.html: goldenpi.com/bond-utsav in a winter theme (taste-skill build).

The page itself is hand-made; this writes its data parts between GEN markers,
from the server-rendered snapshot crawl/raw/prod_bond-utsav-2026-12-10.html
(curl with the gp-locale cookie, 2026-12-10):

    hero-deal   the Deal of the Day card in the hero
    popular     "Most Popular in Bond Utsav", 10 cards
    new         "Newly Launched", 3 cards
    category    "Choose Your Category": the ten pills, All Bonds' rows

Only All Bonds is server-rendered; the other nine category lists are fetched
in the browser, so their pills are written disabled (marked DATA).
It also puts on the released navbar (portfolio.html's, Bond Utsav current) and
the logged-in footer, as _web_v1.py does, and fetches issuer logos the repo
lacks into assets/img/. Then: node crawl/check.js

    python3 pages/_utsav_winter.py
"""
import html
import os
import re
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import _build as B  # noqa: E402

SNAP = os.path.join(ROOT, "crawl/raw/prod_bond-utsav-2026-12-10.html")
PAGE = os.path.join(HERE, "bond-utsav-winter.html")
SITE = "https://goldenpi.com"


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def logo_url(src):
    """The S3 address inside a /_next/image?url=... src."""
    q = urllib.parse.urlparse(html.unescape(src)).query
    return urllib.parse.parse_qs(q)["url"][0]


def local_logo(url):
    """assets/img/<the S3 file name, made safe>, fetched once. The repo's own rule:
    every run of characters outside [A-Za-z0-9._] becomes one '-'."""
    name = re.sub(r"[^A-Za-z0-9._]+", "-", urllib.parse.unquote(url.rsplit("/", 1)[1]))
    path = os.path.join(ROOT, "assets/img", name)
    if not os.path.exists(path):
        req = urllib.request.Request(url.replace(" ", "%20"), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
            f.write(r.read())
        print("fetched", name)
    return "../assets/img/" + name


def cards(chunk):
    """Every gp-secondary-bond-card in a slice of the snapshot, in order."""
    out = []
    for m in re.finditer(r'<a class="gp-secondary-bond-card-link[^"]*" href="([^"]+)">(.*?)</article></a>', chunk, re.S):
        href, a = m.group(1), m.group(2)
        g = lambda cls: text(re.search(r'class="%s">(.*?)</(?:p|h3|span)>' % re.escape(cls), a, re.S).group(1))
        rate = re.search(r'rate-value"><span>([^<]+)</span>', a).group(1)
        metrics = dict(zip([text(x) for x in re.findall(r'metric-label">(.*?)</p>', a)],
                           [text(x) for x in re.findall(r'metric-value">(.*?)</p>', a)]))
        out.append({
            "href": SITE + html.unescape(href),
            "logo": local_logo(logo_url(re.search(r'<img [^>]*src="([^"]+)"', a).group(1))),
            "issuer": g("gp-secondary-bond-card__issuer"),
            "sold": g("gp-secondary-bond-card__sold"),
            "rate": rate,
            "was": g("gp-secondary-bond-card__rate-meta"),
            "tags": [text(t) for t in re.findall(r'__tag">(.*?)</span>', a)],
            "tenure": metrics["Tenure"], "payout": metrics["Payout"], "rating": metrics["Rating"],
            "note": g("gp-secondary-bond-card__urgency-text"),
        })
    if not out:
        sys.exit("no bond cards found: the snapshot's markup changed")
    return out


def card_html(c):
    e = html.escape
    tags = "".join('<li>%s</li>' % e(t) for t in c["tags"])
    return f'''<li><a class="card bu-card" href="{e(c["href"])}">
            <div class="bu-card__id"><img src="{e(c["logo"])}" alt="" width="40" height="40" loading="lazy"><div><h3>{e(c["issuer"])}</h3><p class="bu-card__sold">{e(c["sold"])}</p></div></div>
            <p class="bu-card__rate"><b>{e(c["rate"])}</b><span>% p.a.</span> <s>{e(c["was"])}</s></p>
            <ul class="bu-card__tags">{tags}</ul>
            <dl class="bu-card__facts"><div><dt>Tenure</dt><dd>{e(c["tenure"])}</dd></div><div><dt>Payout</dt><dd>{e(c["payout"])}</dd></div><div><dt>Rating</dt><dd>{e(c["rating"])}</dd></div></dl>
            <p class="bu-card__note">{e(c["note"])}</p>
          </a></li>'''


def row_html(c):
    e = html.escape
    return f'''<li><a class="bu-row" href="{e(c["href"])}">
            <span class="bu-row__id"><img src="{e(c["logo"])}" alt="" width="32" height="32" loading="lazy"><b>{e(c["issuer"])}</b></span>
            <span class="bu-row__rate"><b>{e(c["rate"])}% p.a.</b> <s>{e(c["was"])}</s></span>
            <span><span class="bu-row__k">Tenure</span> {e(c["tenure"])}</span>
            <span><span class="bu-row__k">Payout</span> {e(c["payout"])}</span>
            <span><span class="bu-row__k">Rating</span> {e(c["rating"])}</span>
            <span class="bu-row__sold">{e(c["sold"])}</span>
          </a></li>'''


def hero_deal(s):
    a = re.search(r'<article class="bond-utsav-deal"[^>]*>(.*?)</article>', s, re.S).group(1)
    dl = dict(zip([text(x) for x in re.findall(r"<dt[^>]*>(.*?)</dt>", a)], [text(x) for x in re.findall(r"<dd[^>]*>(.*?)</dd>", a)]))
    issuer = text(re.search(r'class="bond-utsav-deal__name">(.*?)</p>', a, re.S).group(1))
    rate = text(re.search(r'class="bond-utsav-deal__rate-value">(.*?)</span>', a).group(1))
    href = SITE + html.unescape(re.search(r'class="bond-utsav-deal__cta" href="([^"]+)"', a).group(1))
    logo = local_logo(logo_url(re.search(r'<img [^>]*src="([^"]+)"', a).group(1)))
    e = html.escape
    facts = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (e(k), e(v)) for k, v in dl.items())
    return href, f'''<article class="bu-deal" aria-labelledby="bu-deal-h">
            <p class="bu-deal__tag" id="bu-deal-h">Deal of the Day</p>
            <div class="bu-deal__id"><img src="{e(logo)}" alt="" width="44" height="44"><p>{e(issuer)}</p></div>
            <p class="bu-deal__rate"><b>{e(rate)}</b> <span>p.a.</span></p>
            <dl class="bu-deal__facts">{facts}</dl>
          </article>'''


def credits(page):
    """The one credits line at the foot of the footer, linking the credits page (taste-skill copy.md,
    Credits), and that page, from assets/img/winter/credits.json (photos.mjs fetch)."""
    import json
    photos = json.load(open(os.path.join(ROOT, "assets/img/winter/credits.json"), encoding="utf-8"))["photos"]
    e = html.escape
    items = "\n".join('    <li><a href="%s">%s</a>, %s, %s</li>' % (e(p["page"]), e(p["alt"]), e(p["by"]), e(p["licence"])) for p in photos)
    open(os.path.join(HERE, "bond-utsav-winter-credits.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<!-- generated by pages/_utsav_winter.py: the photographs on bond-utsav-winter.html (stand-ins) -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Photograph credits: Bond Utsav winter</title>
<link rel="icon" href="../assets/img/goldenpi-logo.svg" type="image/svg+xml">
<style>body {{ margin: 0; background: #0e0c09; color: #f4e9c8; font: 16px/1.6 system-ui, sans-serif; }} main {{ max-width: 760px; margin: 0 auto; padding: 64px 24px; }} a {{ color: #d4af37; }} li {{ margin-bottom: 8px; }}</style>
</head>
<body>
<main>
  <h1>Photograph credits</h1>
  <p><a href="bond-utsav-winter.html">Back to Bond Utsav</a></p>
  <ul>
{items}
  </ul>
</main>
</body>
</html>
""")
    block = ('<!-- GEN:credits -->\n  <div class="gp-shell ft__inner"><p class="bu-credits"><a class="u" style="display:inline-flex;align-items:center;min-height:44px" href="bond-utsav-winter-credits.html">Photographs via Wikimedia Commons</a></p></div>\n  <!-- /GEN:credits -->\n')
    page = re.sub(r"<!-- GEN:credits -->.*?<!-- /GEN:credits -->\n", "", page, flags=re.S)
    i = page.index("</footer>", page.index('<footer class="ft'))
    return page[:i] + block + page[i:]


def put(page, name, body):
    pat = re.compile(r"(<!-- GEN:%s -->\n).*?(\s*<!-- /GEN:%s -->)" % (name, name), re.S)
    page, n = pat.subn(lambda m: m.group(1) + body + m.group(2), page)
    if n != 1:
        sys.exit("%s: GEN:%s markers not found once" % (PAGE, name))
    return page


def main():
    s = open(SNAP, encoding="utf-8").read()
    s = s[s.index("<body"):]
    pop_at, new_at, cat_at = (s.index(k) for k in ("Most Popular in Bond Utsav</h2>", "Newly Launched</h2>", "Choose Your Category</h1>"))
    popular, new, allb = cards(s[pop_at:new_at]), cards(s[new_at:cat_at]), cards(s[cat_at:s.index("<footer")])
    pills = [text(p) for p in re.findall(r'role="tab"[^>]*>(?:<img[^>]*>)?(.*?)</button>', s[cat_at:])][:10]
    if pills[0] != "All Bonds" or len(pills) != 10:
        sys.exit("category pills changed: %r" % pills)
    href, deal = hero_deal(s)

    page = open(PAGE, encoding="utf-8").read()
    page = put(page, "hero-deal", "          " + deal)
    page = re.sub(r'(<a class="btn btn--primary" id="hero-invest" href=")[^"]*"', r'\g<1>%s"' % html.escape(href), page)
    half = (len(popular) + 1) // 2
    page = put(page, "popular-1", "\n".join("          " + card_html(c) for c in popular[:half]))
    page = put(page, "popular-2", "\n".join("          " + card_html(c) for c in popular[half:]))
    page = put(page, "new", "\n".join("          " + card_html(c) for c in new))
    pill_html = ['<span class="bu-pill is-on" aria-current="true">All Bonds</span>'] + [
        '<span class="bu-pill" aria-disabled="true">%s</span>' % html.escape(p) for p in pills[1:]]
    page = put(page, "category-pills", "          " + "\n          ".join(pill_html))
    page = put(page, "category", "\n".join("          " + row_html(c) for c in allb))

    # the released chrome, as _web_v1.final_chrome builds it, with this page's links kept in pages/
    import _web_v1 as W
    nav = W.final_navbar()
    nav, n = re.subn(r'class="(nb__link[^"]*)"( href="[^"]*")(><span[^>]*></span>|><img[^>]*>)<span>Bond Utsav</span>',
                     r'class="\1 is-current"\2 aria-current="page"\3<span>Bond Utsav</span>', nav, count=1)
    if n != 1:
        sys.exit("navbar: Bond Utsav item not found")
    page, n = W.NAVBAR.subn(lambda m: nav, page, count=1)
    if n != 1:
        sys.exit("%s: navbar not found" % PAGE)
    page = B.ggn_footer("bond-utsav-winter.html", page, "footer-ggn-login.html")
    page = credits(page)
    open(PAGE, "w", encoding="utf-8").write(page)
    print("wrote %s: %d popular, %d new, %d all-bonds rows" % (os.path.relpath(PAGE, ROOT), len(popular), len(new), len(allb)))


if __name__ == "__main__":
    main()
