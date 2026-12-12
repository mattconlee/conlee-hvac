import subprocess, os
from PIL import Image
root = os.path.dirname(os.path.abspath(__file__))
raw = os.path.join(root, '..', 'raw'); out = os.path.join(root, '..', 'src', 'assets', 'img')
for line in open(os.path.join(root, 'photos.txt')):
    if not line.strip(): continue
    pid, name, w = line.split(); w = int(w)
    src = os.path.join(raw, f'{pid}.jpg')
    if not os.path.exists(src):
        url = f'https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w=2600'
        if subprocess.run(['curl', '-sS', '-m', '60', '-f', '-o', src, url]).returncode: print('FAIL', pid); continue
    im = Image.open(src).convert('RGB')
    hero = w > 1600
    full = 2000 if hero else 1400
    variants = [(full, '', 62 if hero else 66), (800, '-800', 64)]
    if hero: variants.insert(1, (1280, '-1280', 64))
    for tw, suf, q in variants:
        c = im.copy()
        if c.height > c.width: tw = min(tw, round(tw * 0.72))   # portrait: keep it lighter
        if c.width > tw: c = c.resize((tw, round(c.height * tw / c.width)), Image.LANCZOS)
        c.save(os.path.join(out, f'{name}{suf}.webp'), 'WEBP', quality=q, method=6)
