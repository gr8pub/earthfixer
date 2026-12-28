"""Fail if any page's inline script is not allowed by its Content-Security-Policy.
After editing a script, run:  python3 tools/check_csp.py --fix"""
import base64, hashlib, pathlib, re, sys

bad = []
for page in pathlib.Path('.').rglob('*.html'):
    text = page.read_bytes().decode('utf-8')
    csp = re.search(r'Content-Security-Policy" content="([^"]*)"', text)
    if not csp:
        continue
    for attrs, body in re.findall(r'<script([^>]*)>(.*?)</script>', text, re.S):
        if 'src=' in attrs or 'ld+json' in attrs:
            continue
        h = 'sha256-' + base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
        if "'" + h + "'" not in csp.group(1):
            bad.append((page, h))

if bad and '--fix' in sys.argv:
    for page, h in bad:
        text = page.read_bytes().decode('utf-8')
        assert len(re.findall(r"'sha256-[^']+'", text)) == 1, f'{page}: fix by hand, use {h}'
        page.write_bytes(re.sub(r"'sha256-[^']+'", lambda m: "'" + h + "'", text).encode())
        print('fixed', page)
    sys.exit(0)

for page, h in bad:
    print(f'{page}: script blocked, policy needs \'{h}\'')
sys.exit(1 if bad else 0)
