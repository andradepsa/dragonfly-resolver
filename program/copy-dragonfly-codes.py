#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 12 | dragonfly-resolver/program/copy-dragonfly-codes.py | TOP 23 dgfly | estado: usado
# Resumo: copia codigo e URL sem trocar
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P01-eh-atividade | parte eh_atividade | linha 0087
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P02-get | parte _get | linha 0093
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P03-papers | parte papers | linha 0098
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P04-codigo-central | parte codigo_central | linha 0127
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P05-central | parte central | linha 0135
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P06-copy | parte copy | linha 0149
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P07-main | parte main | linha 0155
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P08-main | parte main | linha 0183
#   entrada: papers e Central | saida: data dgfly | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Copia, sem trocar codigo, so codigo+URL para a pasta data/ do dgfly.
Fontes (somente leitura): papers Dragonfly (articles-index do repo
andradepsa/dragonfly, que agrega d-fly e disciplinas) e atividades da
Central de Estudos (sitemap de matematico10.com.br, mesmo filtro e mesmo
codigo deterministico de program/central_codes.py, nao alterado).
Destino: reutiliza merge() de program/sync-data.py (nao alterado): nao
duplica, nao sobrescreve conflito, reconhece pasta cheia e cria/reconhece
a proxima pasta de 1 GB, inclusive repositorio filho.
Uso: python3 program/copy-dragonfly-codes.py [--limit N] [--root PASTA]
--limit N = no maximo N codigos de CADA fonte (0 = todos)."""
import argparse, hashlib, importlib.util, json, os, re, sys
import urllib.error, urllib.request
from pathlib import Path
HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("sync_data", HERE / "sync-data.py")
sync = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(sync)
INDEX = "https://raw.githubusercontent.com/andradepsa/dragonfly/main/articles-index/{:04d}.json"
# Paper page today (Paulo, 2026-12-24: out of Cloudflare): discipline repo
# on GitHub Pages. The articles-index "base" still says d-fly.pages.dev;
# do not copy that old address. Same map as fly/stats.html.
REPOS = {"Mathematics": "mathematics", "Portuguese": "portuguese",
         "English": "english", "Chemistry": "chemistry",
         "Physics": "physics", "History": "history",
         "Geography": "geography", "Biology": "biology",
         "Philosophy": "philosophy", "Sociology": "sociology",
         "Literature": "literature", "General Knowledge": "general-knowledge",
         "Computer Science": "computer-science", "Game": "game"}
SITEMAP = "https://www.matematico10.com.br/sitemap.xml"
# Igual a central_codes.py (sentinela, nao alterado):
ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
BASE_CENTRAL = "https://www.matematico10.com.br/projetos/B/"
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P01-eh-atividade
def eh_atividade(url):
    if not url.startswith(BASE_CENTRAL):
        return False
    resto = url[len(BASE_CENTRAL):].strip("/")
    return "/" not in resto and (resto.startswith("trilha-") or resto.endswith("-no-enem"))
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P02-get
def _get(url, opener):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 copy-dragonfly-codes"})
    with opener(req, timeout=60) as r:
        return r.read()
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P03-papers
def papers(limit=0, opener=urllib.request.urlopen):
    pairs, n = {}, 1
    while True:
        try:
            items = json.loads(_get(INDEX.format(n), opener))
        except urllib.error.HTTPError as e:
            if e.code == 404 and n > 1:
                break
            raise
        for it in items:
            code, slug = str(it.get("code") or ""), str(it.get("slug") or "")
            if not code or not slug:
                continue
            full = code if code.startswith("Dragonfly-") else "Dragonfly-" + code
            repo = REPOS.get(str(it.get("discipline") or ""))
            if repo:
                url = (f"https://andradepsa.github.io/dragonfly-{repo}"
                       f"/articles/{slug}/")
            else:  # unknown discipline: keep source base, never invent
                base = str(it.get("base") or "https://d-fly.pages.dev").rstrip("/")
                url = f"{base}/articles/{slug}/"
            if full in pairs and pairs[full] != url:
                raise SystemExit(f"CONFLITO na fonte papers: {full}")
            pairs[full] = url
            if limit and len(pairs) >= limit:
                return pairs
        n += 1
    return pairs
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P04-codigo-central
def codigo_central(url):
    # Igual a central_codes.py: sha256, primeiros 8 bytes, base62, 12 chars.
    h = hashlib.sha256(url.encode()).digest()
    num = int.from_bytes(h[:8], "big"); s = ""
    for _ in range(12):
        num, r = divmod(num, 62); s = ALFABETO[r] + s
    return "Dragonfly-" + s
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P05-central
def central(limit=0, opener=urllib.request.urlopen):
    xml = _get(SITEMAP, opener).decode("utf-8", "replace"); pairs = {}
    for url in sorted(set(re.findall(r"<loc>([^<]+)</loc>", xml))):
        url = url.strip()
        if not eh_atividade(url):
            continue
        code = codigo_central(url)
        if code in pairs and pairs[code] != url:
            raise SystemExit(f"CONFLITO na fonte Central: {code}")
        pairs[code] = url
        if limit and len(pairs) >= limit:
            break
    return pairs
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P06-copy
def copy(root, pairs, limit_bytes=None, token=""):
    kwargs = {"token": token} if token else {}
    if limit_bytes:
        kwargs["limit"] = limit_bytes
    return sync.merge(Path(root), dict(pairs), **kwargs)
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P07-main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--root", default=str(HERE.parent))
    a = ap.parse_args()
    src = {"papers": papers(a.limit), "central": central(a.limit)}
    pairs = {}
    for name, got in src.items():
        print(f"FONTE {name}: {len(got)} codigo(s)")
        if not got:
            raise SystemExit(f"ERRO fonte {name} vazia; nada gravado")
        for code, url in got.items():
            print(f"  ENTRADA {name} {code} -> {url}")
            if code in pairs and pairs[code] != url:
                raise SystemExit(f"CONFLITO entre fontes: {code}")
            pairs[code] = url
    before = sync.load_all(Path(a.root))
    added, folders, pending = copy(a.root, pairs, token=os.environ.get("GH_PAT", ""))
    after = sync.load_all(Path(a.root))
    for code, url in pairs.items():
        state = "novo" if code not in before else "ja existia (sem duplicar)"
        ok = after.get(code) == url
        print(f"  SAIDA {code} -> {after.get(code)} [{state}; confere={ok}]")
        if not ok:
            raise SystemExit(f"FALHA ao gravar {code}")
    print(f"RESUMO entradas={len(pairs)} adicionados={added} pastas_criadas={folders} repos_filhos_pendentes={pending} total_data={len(after)}")
    return 0
# INDICE-MARCA dragonfly-resolver/program/copy-dragonfly-codes.py#P08-main
if __name__ == "__main__":
    sys.exit(main())
