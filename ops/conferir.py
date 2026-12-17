import pathlib, re, sys, urllib.parse
raiz = pathlib.Path(sys.argv[1]).resolve()
faltam = {}
for html in raiz.rglob("*.html"):
    t = html.read_text(encoding="utf-8")
    for ref in re.findall(r'(?:src|href)="([^"]+)"', t) + re.findall(r'url\(([^)]+)\)', t):
        ref = ref.strip("'\" ")
        if re.match(r'^([a-z]+:|//|#|data:)', ref) or not ref:
            continue
        caminho = urllib.parse.unquote(ref.split("#")[0])
        alvo = (html.parent / caminho).resolve()
        if alvo.is_dir():
            alvo = alvo / "index.html"
        if not alvo.exists():
            faltam.setdefault(ref, set()).add(str(html.relative_to(raiz)))
for ref, onde in sorted(faltam.items())[:40]:
    print(ref, "<-", len(onde), "páginas")
print("total de referências faltando:", len(faltam))
