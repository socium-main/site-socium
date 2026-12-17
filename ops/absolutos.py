"""Lista os arquivos pedidos por endereço completo (https://socium-sf.com/...) que não existem na cópia.
Uso: python3 -I absolutos.py <pasta-do-site>"""
import pathlib, re, sys, urllib.parse
raiz = pathlib.Path(sys.argv[1])
faltam = set()
for arq in list(raiz.rglob("*.html")) + list(raiz.rglob("*.js*")) + list(raiz.rglob("*.css*")):
    if ".git" in arq.parts:
        continue
    t = arq.read_text(encoding="utf-8", errors="ignore").replace("\\/", "/")
    for url in re.findall(r'https?://socium-sf\.com(/[^"\'\s)<>\\,]*)', t):
        caminho = urllib.parse.unquote(url.split("#")[0].split("?")[0])
        if not re.search(r'\.[a-z0-9]{2,5}$', caminho, re.I):
            continue  # páginas e pastas: já conferidas como links relativos
        if caminho.startswith(("/wp-json", "/xmlrpc", "/wp-admin", "/wp-login", "/feed", "/comments")):
            continue
        if not (raiz / caminho.lstrip("/")).exists():
            faltam.add(caminho)
for c in sorted(faltam):
    print(c)
