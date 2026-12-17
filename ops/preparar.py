"""Prepara a cópia estática do socium-sf.com para o GitHub Pages.
Uso: python3 -I preparar.py <pasta-origem> <pasta-destino>"""
import pathlib, re, shutil, sys

origem, destino = map(pathlib.Path, sys.argv[1:3])
if destino.exists():
    shutil.rmtree(destino)
shutil.copytree(origem, destino)

def decodificar(hexa: str) -> str:
    chave = int(hexa[:2], 16)
    return "".join(chr(int(hexa[i:i + 2], 16) ^ chave) for i in range(2, len(hexa), 2))


def remover_div(t: str, abertura: str) -> tuple[str, int]:
    """Tira o <div> que começa com `abertura`, contando os <div> aninhados."""
    inicio = t.find(abertura)
    if inicio < 0:
        return t, 0
    profundidade, pos = 0, inicio
    for m in re.finditer(r"<div\b|</div>", t[inicio:]):
        profundidade += 1 if m.group(0) == "<div" else -1
        if profundidade == 0:
            fim = inicio + m.end()
            return t[:inicio] + t[fim:], 1
    raise SystemExit(f"div sem fechamento: {abertura}")

RODAPE_ANTES = "©Socium 2025. Todos os direitos reservados."
RODAPE_DEPOIS = (RODAPE_ANTES + "<br>Pedro Antonio Dias Esquerdo Consultoria em Tecnologia LTDA"
                 " · CNPJ 57.158.994/0001-96")

contagem = {"emails_link": 0, "emails_texto": 0, "scripts_cf": 0, "rodape": 0, "links_index": 0, "comentarios": 0}
for html in destino.rglob("*.html"):
    t = html.read_text(encoding="utf-8")
    # comentários do blog (spam de cassino) e o formulário que só funciona no WordPress
    t, n = remover_div(t, '<div class="post-comments-wrapper">')
    contagem["comentarios"] += n
    # e-mails escondidos pela Cloudflare voltam a ser mailto e texto
    t, n = re.subn(r'href="[^"]*cdn-cgi/l/email-protection#([0-9a-f]+)"',
                   lambda m: f'href="mailto:{decodificar(m.group(1))}"', t)
    contagem["emails_link"] += n
    t, n = re.subn(r'<(span|a)[^>]*class="__cf_email__"[^>]*data-cfemail="([0-9a-f]+)"[^>]*>\[email(?:&#160;|\s)protected\]</\1>',
                   lambda m: decodificar(m.group(2)), t)
    contagem["emails_texto"] += n
    t, n = re.subn(r'<script data-cfasync="false" src="[^"]*cdn-cgi/scripts/[^"]*email-decode\.min\.js"></script>', "", t)
    contagem["scripts_cf"] += n
    # links relativos sem o index.html, como no site de hoje
    t, n = re.subn(r'(href="(?![a-z]+:|//)[^"#?]*?)index\.html(?=["#?])',
                   lambda m: m.group(1) if m.group(1) != 'href="' else 'href="./', t)
    contagem["links_index"] += n
    if RODAPE_ANTES in t:
        t = t.replace(RODAPE_ANTES, RODAPE_DEPOIS, 1)
        contagem["rodape"] += 1
    html.write_text(t, encoding="utf-8")

(destino / ".nojekyll").write_text("")
print(contagem)
sobra = [str(p) for p in destino.rglob("*.html") if "cdn-cgi" in p.read_text(encoding="utf-8")]
print("ainda com cdn-cgi:", sobra[:5])
