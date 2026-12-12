"""Build the Conlee HVAC concept site into ../site/"""
import hashlib, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as S
import p_company, p_res, p_com

OUT = os.path.join(S.ROOT, 'site')


def vhash(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:10]


def render(p, css_v, js_v):
    depth = p['path'].count('/')
    r = '/' if p['path'] == '404.html' else '../' * depth
    top = S.chrome_top(p)
    body = p['body']
    foot = S.footer(p)
    main = f'<main id="main">{body}</main>'
    inner = top + main + foot
    doc = (S.head(p, r, css_v, js_v)
           + f'\n<body class="d-{p["div"]}{" " + p["cls"] if p.get("cls") else ""}" data-root="{r}">\n'
           + S.sprite(inner) + '\n' + inner + '\n</body>\n</html>\n')
    doc = doc.replace('"~/', '"' + r).replace("'~/", "'" + r)
    # srcset entries after the first
    doc = re.sub(r', ~/', ', ' + r, doc)
    return doc


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(S.SRC, 'assets'), os.path.join(OUT, 'assets'))
    srv = os.path.join(S.SRC, 'server')
    for root, _, files in os.walk(srv):
        for f in files:
            src = os.path.join(root, f)
            dst = os.path.join(OUT, os.path.relpath(src, srv))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
    css_v = vhash(os.path.join(OUT, 'assets/css/site.css'))
    js_v = vhash(os.path.join(OUT, 'assets/js/site.js'))
    pages = p_company.PAGES + p_res.PAGES + p_com.PAGES
    seen = set()
    for p in pages:
        assert p['path'] not in seen, p['path']
        seen.add(p['path'])
        dst = os.path.join(OUT, p['path'])
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, 'w').write(render(p, css_v, js_v))
    # link check
    bad = []
    for p in pages:
        doc = open(os.path.join(OUT, p['path'])).read()
        base = os.path.dirname(os.path.join(OUT, p['path']))
        for href in re.findall(r'(?:href|src)="([^"#?:]+)(?:[#?][^"]*)?"', doc):
            if href.startswith(('http', 'mailto', 'tel', 'data')) or not href:
                continue
            tgt = os.path.join(OUT, href.lstrip('/')) if href.startswith('/') else os.path.join(base, href)
            if not os.path.exists(os.path.normpath(tgt)):
                bad.append((p['path'], href))
        for s in re.findall(r'srcset="([^"]+)"', doc):
            for part in s.split(','):
                u = part.strip().split(' ')[0]
                tg = os.path.join(OUT, u.lstrip('/')) if u.startswith('/') else os.path.join(base, u)
                if not os.path.exists(os.path.normpath(tg)):
                    bad.append((p['path'], u))
    for b in sorted(set(bad)):
        print('BROKEN', *b)
    print(f'built {len(pages)} pages -> {OUT}')


if __name__ == '__main__':
    main()
