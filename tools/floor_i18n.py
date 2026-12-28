"""Build floor/<lang>/index.html from the English floor/index.html plus floor_i18n_text.py.
Run from the repository root after changing either:  python3 tools/floor_i18n.py
It stops if an English line it expects is no longer on the page."""
import base64, hashlib, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from floor_i18n_text import EN, TEXT, LANGS

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'floor/index.html').read_text(encoding='utf-8')

def switcher(current):
    out = []
    for code, tag, name in [('', 'en', 'English')] + [(c, TEXT[c]['_tag'], TEXT[c]['_name']) for c in LANGS]:
        if code == current:
            out.append(f'<b lang="{tag}">{name}</b>')
        else:
            up = '' if not current else '../'
            out.append(f'<a lang="{tag}" hreflang="{tag}" href="{up}{code + "/" if code else ""}">{name}</a>' if (up or code)
                       else f'<a lang="{tag}" hreflang="{tag}" href="./">{name}</a>')
    return '<p class="small" data-langs>' + ' · '.join(out) + '</p>'

def rehash(page):
    hashes = ["'sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode() + "'"
              for s in re.findall(r'<script>(.*?)</script>', page, re.S)]
    return re.sub(r"script-src [^;]*;", lambda m: 'script-src ' + ' '.join(hashes) + ';', page, count=1)

def js(text, exprs):
    """Turn 'a {n} b' into a JavaScript concatenation."""
    parts = re.split(r'\{(\w+)\}', text)
    bits = [exprs[p] if i % 2 else '"' + p + '"' for i, p in enumerate(parts) if i % 2 or p]
    return ' + '.join(bits)

def build(lang):
    t = TEXT[lang]
    page = re.sub(r'\n    <p class="small" data-langs>.*?</p>', '', src)
    missing = [k for k, *_ in EN if k not in t]
    assert not missing, f'{lang}: no translation for {missing}'
    # longest English first, so that a short line never eats part of a longer one
    for key, old, new in sorted(((k, o, n) for k, o, n in EN), key=lambda e: -len(e[1])):
        assert old in page, f'{lang}: English line not found: {key}: {old[:60]}'
        val = t[key]
        if key == 'tab':
            # this one sits inside a single-quoted string that carries on after it
            out = "'" + re.sub(r'\{(\w+)\}', lambda m: "' + " + new[m.group(1)] + " + '", val)
        elif isinstance(new, dict):
            before, after = {'s_slow': ('return ', ';'), 's_strong': ('return ', ';'), 's_warm': ('return ', ';'),
                             'banner': (' ', ';'), 'weeksum': ('', ';'), 'hold': ('n: ', ',')}[key]
            out = before + js(val, new) + after
        else:
            out = new.replace('§', val)
        page = page.replace(old, out)
    page = page.replace('<html lang="en-GB">', f'<html lang="{t["_tag"]}">')
    page = page.replace('https://fix.earthfixer.org/floor/', f'https://fix.earthfixer.org/floor/{lang}/')
    page = page.replace('<link rel="manifest" href="manifest.webmanifest">\n', '')
    page = page.replace('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"')
    page = page.replace('register("sw.js")', 'register("../sw.js")')
    page = page.replace('href="../#sources"', 'href="../../#sources"').replace('<a href="../">', '<a href="../../">')
    head = f'<a href="../../">{t["back"]}</a>'
    assert head in page, lang + ': back link'
    page = page.replace(head, head + '\n    ' + switcher(lang) +
                        f'\n    <p class="small muted">{t["_machine"]} <a lang="en" hreflang="en" href="../">English</a></p>')
    out = root / 'floor' / lang / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(rehash(page), encoding='utf-8')

for lang in LANGS:
    build(lang)
# the English page gets the same language row
src = re.sub(r'\n    <p class="small" data-langs>.*?</p>', '', src)
src = src.replace('<a href="../">Back to EarthFixer</a>', '<a href="../">Back to EarthFixer</a>\n    ' + switcher(''))
(root / 'floor/index.html').write_text(rehash(src), encoding='utf-8')
print('built', ', '.join(LANGS))
