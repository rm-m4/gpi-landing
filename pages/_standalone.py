"""Make a page shareable as ONE file: share/<page>.html, with its local stylesheets inlined and every local file they
or the page point at (fonts, images) turned into a data: URI. Remote URLs (S3, CloudFront, CDNs) stay as they are.

    python3 pages/_standalone.py bond-utsav-winter7.html
"""
import base64, mimetypes, pathlib, re, sys

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / 'share'
mimetypes.add_type('font/woff2', '.woff2')
mimetypes.add_type('image/webp', '.webp')
mimetypes.add_type('image/svg+xml', '.svg')


def data_uri(path):
    if not path.is_file():
        sys.exit(f'missing local file: {path}')
    mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()


def local(ref):
    return not re.match(r'^(?:[a-z]+:|//|#)', ref)


def css_urls(css, base):
    def sub(m):
        ref = m.group(2).strip()
        return m.group(0) if not local(ref) else f'url("{data_uri((base / ref.split("?")[0]).resolve())}")'
    return re.sub(r'url\((["\']?)([^)"\']+)\1\)', sub, css)


def build(name):
    page = HERE / name
    s = page.read_text(encoding='utf-8')
    # stylesheets -> <style>; preloads of local files are dropped (everything is already in the file)
    def link(m):
        tag = m.group(0)
        href = re.search(r'href="([^"]+)"', tag)
        if not href or not local(href.group(1)):
            return tag
        if 'rel="stylesheet"' in tag:
            path = (page.parent / href.group(1)).resolve()
            return '<style>' + css_urls(path.read_text(encoding='utf-8'), path.parent) + '</style>'
        if 'rel="preload"' in tag:
            return ''
        return tag
    s = re.sub(r'<link\b[^>]*>', link, s)
    # url(&quot;...&quot;) in style attributes, url(...) in <style> blocks, src="..." on images
    s = re.sub(r'url\(&quot;([^&]+)&quot;\)',
               lambda m: m.group(0) if not local(m.group(1)) else f'url(&quot;{data_uri((page.parent / m.group(1)).resolve())}&quot;)', s)
    s = re.sub(r'(<style\b[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + css_urls(m.group(2), page.parent) + m.group(3), s, flags=re.S)
    s = re.sub(r'\b(src|href|srcSet|srcset)="([^" ,]+\.(?:svg|png|jpe?g|webp|gif|woff2?))"',
               lambda m: m.group(0) if not local(m.group(2)) else f'{m.group(1)}="{data_uri((page.parent / m.group(2)).resolve())}"', s)
    left = re.findall(r'="(\.\./[^"]+)"|url\((?:&quot;)?(\.\./[^)&]+)', s)
    assert not left, f'local references left: {left[:5]}'
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(s, encoding='utf-8')
    print(f'wrote share/{name} ({len(s.encode()) // 1024} KB)')


for n in sys.argv[1:] or ['bond-utsav-winter7.html']:
    build(n)
