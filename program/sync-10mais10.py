#!/usr/bin/env python3
"""Atualiza as 10 paginas de consulta e 10 de gerar atras do dgfly.
Versao 2026-12-25 18:32 America/Sao_Paulo. Quem fez: andradepsageral2@gmail.com
10 sites GitHub (dgfly-consulta-01..10); em cada site, a pagina de consulta
na raiz e a de gerar em /gera/. GitHub barrou criar 20 repos de uma vez
(too many repositories, too quickly), entao consulta e gera dividem o site.
Le data/codes-*.json deste repo, parte os codigos em arquivos pequenos e
copia para os 10 sites. Codigo existente nao muda. Se uma copia atrasar,
a pagina principal cai para a leitura central data/.
"""
import hashlib, json, os, subprocess, sys, tempfile

VER = "2026-12-25 18:32 America/Sao_Paulo"
TOKEN = os.environ.get("GH_PAT") or os.environ.get("GITHUB_TOKEN") or ""

def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        print("ERRO", cmd[0], r.stderr[-300:])
    return r.returncode == 0

def main():
    tot = {}
    idx = json.load(open("data/index.json"))
    for f in idx["files"]:
        if os.path.exists(f):
            tot.update(json.load(open(f)))
    por_codigo, por_url = {}, {}
    for code, url in tot.items():
        suf = code
        for sep in "-_.~":
            suf = suf.split(sep)[-1]
        if suf:
            por_codigo.setdefault("p-%02x" % ord(suf[0]), {})[code] = url
        b = hashlib.sha256(url.encode()).digest()[0] >> 2
        por_url.setdefault("u-%02d" % b, {})[url] = code
    stats = {"total": len(tot), "versao": VER, "quem": "andradepsageral2@gmail.com"}
    ok = 0
    for n in range(1, 11):
        nome = f"dgfly-consulta-{n:02d}"
        with tempfile.TemporaryDirectory() as td:
            url = f"https://x-access-token:{TOKEN}@github.com/andradepsa/{nome}.git"
            if not run(["git", "clone", "-q", "--depth", "1", url, td + "/r"]):
                continue
            for sub, parts in (("data", por_codigo), ("gera/data", por_url)):
                d = os.path.join(td, "r", sub)
                os.makedirs(d, exist_ok=True)
                for nome_f, dados in parts.items():
                    json.dump(dados, open(f"{d}/{nome_f}.json", "w"),
                              ensure_ascii=False, separators=(",", ":"))
                json.dump(stats, open(f"{d}/stats.json", "w"))
            run(["git", "add", "-A"], cwd=td + "/r")
            r = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=td + "/r")
            if r.returncode == 0:
                print(nome, "sem mudanca"); ok += 1; continue
            run(["git", "-c", "user.name=andradepsa",
                 "-c", "user.email=andradepsageral2@gmail.com",
                 "commit", "-qm", f"atualiza codigos {VER} andradepsageral2@gmail.com"],
                cwd=td + "/r")
            if run(["git", "push", "-q"], cwd=td + "/r"):
                print(nome, "atualizado"); ok += 1
    print("codigos", len(tot), "sites ok", ok, "de 10 (20 paginas)")
    return 0 if ok == 10 else 1

if __name__ == "__main__":
    sys.exit(main())
