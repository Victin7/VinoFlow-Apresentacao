"""Gera o index.html final embutindo as imagens de src/assets no template.

Uso (na raiz do repositório):  python3 src/build.py
"""
import base64
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent
template = (root / 'index.template.html').read_text(encoding='utf-8')
cache = {}


def data_uri(match):
    name = match.group(1)
    if name not in cache:
        path = root / 'assets' / name
        mime = 'image/png' if name.endswith('.png') else 'image/jpeg'
        cache[name] = f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()
    return cache[name]


html = re.sub(r'\{\{([\w.-]+)\}\}', data_uri, template)
out = root.parent / 'index.html'
out.write_text(html, encoding='utf-8')
print(f'{out} gerado ({len(html) // 1024} KB)')
