#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 10 | dragonfly-resolver/program/backup-identifiers.py | TOP 8 e 23 dgfly | estado: usado
# Resumo: backup identificadores repo separado
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P01-get | parte get | linha 0062
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P02-collect | parte collect | linha 0069
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P03-manifest | parte manifest | linha 0090
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P04-snapshot | parte snapshot | linha 0095
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P05-main | parte main | linha 0118
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P06-main | parte main | linha 0127
#   entrada: papers, Central e dgfly | saida: snapshot com hash | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do TOP 8 e 23 dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Backup de seguranca dos identificadores, em repositorio separado.
Snapshot datado em snapshots/<carimbo>/, nunca apaga nem sobrescreve
historico. Fontes somente leitura: papers (dragonfly articles-index/ +
data/ disciplinas), Central de Estudos (sitemap + central_codes.py +
codigos derivados) e dgfly (data/ e data-*/ locais). Manifesto com
quantidade, bytes e SHA-256 por arquivo; confere integridade relendo.
Se identico ao ultimo snapshot, nao cria duplicado (backup ativo).
Uso: backup-identifiers.py --out PASTA_BACKUP --label antes|depois
"""
import argparse, hashlib, importlib.util, json, os, sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("copy_codes", HERE / "copy-dragonfly-codes.py")
copy = importlib.util.module_from_spec(spec); spec.loader.exec_module(copy)
RAW = "https://raw.githubusercontent.com/andradepsa/dragonfly/main/"
API = "https://api.github.com/repos/andradepsa/dragonfly/contents/"
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P01-get
def get(url):
    h = {"User-Agent": "backup-identifiers"}
    if os.environ.get("GH_PAT"):
        h["Authorization"] = "Bearer " + os.environ["GH_PAT"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
        return r.read()
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P02-collect
def collect(root):
    files = {}
    for folder in ("articles-index",):  # identificadores completos; data/ e conteudo por artigo
        for it in json.loads(get(API + folder)):
            if it.get("type") == "file":
                files[f"papers/{folder}/{it['name']}"] = get(RAW + folder + "/" + it["name"])
    files["central/sitemap.xml"] = get(copy.SITEMAP)
    files["central/central_codes.py"] = get(RAW + "program/central_codes.py")
    central = copy.central(0)
    files["central/codigos.json"] = (json.dumps(central, indent=1, sort_keys=True) + "\n").encode()
    papers = copy.papers(0)
    files["papers/codigos.json"] = (json.dumps(papers, indent=1, sort_keys=True) + "\n").encode()
    for d in sorted(Path(root).glob("data*")):
        if d.is_dir():
            for f in sorted(d.rglob("*")):
                if f.is_file():
                    files[f"dgfly/{d.name}/{f.relative_to(d)}"] = f.read_bytes()
    counts = {"papers_codigos": len(papers), "central_codigos": len(central),
              "dgfly_codigos": len(copy.sync.load_all(Path(root)))}
    return files, counts
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P03-manifest
def manifest(files, counts, label, stamp):
    return {"carimbo_utc": stamp, "rotulo": label, "contagens": counts,
            "arquivos": {k: {"bytes": len(v), "sha256": hashlib.sha256(v).hexdigest()}
                         for k, v in sorted(files.items())}}
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P04-snapshot
def snapshot(out, files, counts, label, stamp=None):
    stamp = stamp or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H%M%SZ")
    man = manifest(files, counts, label, stamp)
    base = Path(out) / "snapshots"; base.mkdir(parents=True, exist_ok=True)
    for old in sorted(base.glob("*/manifest.json"), reverse=True):
        prev = json.loads(old.read_text())
        if prev.get("arquivos") == man["arquivos"]:
            print(f"BACKUP sem mudanca: identico a {old.parent.name}; nada duplicado")
            return old.parent, man, False
        break
    dest = base / f"{stamp}-{label}"
    if dest.exists():
        raise SystemExit(f"RECUSA sobrescrever snapshot existente: {dest}")
    for rel, data in files.items():
        p = dest / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)
    (dest / "manifest.json").write_text(json.dumps(man, indent=1, sort_keys=True) + "\n")
    # Integridade: rele e confere quantidade, bytes e hash de cada arquivo.
    for rel, meta in man["arquivos"].items():
        data = (dest / rel).read_bytes()
        assert len(data) == meta["bytes"] and hashlib.sha256(data).hexdigest() == meta["sha256"], rel
    print(f"BACKUP OK {dest} arquivos={len(files)} bytes={sum(len(v) for v in files.values())} contagens={counts}")
    return dest, man, True
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P05-main
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True)
    ap.add_argument("--label", default="manual"); ap.add_argument("--root", default=str(HERE.parent))
    a = ap.parse_args(); files, counts = collect(a.root)
    print(f"ENTRADA arquivos={len(files)} contagens={counts}")
    dest, man, created = snapshot(a.out, files, counts, a.label)
    print(f"SAIDA {dest} criado={created}")
    return 0
# INDICE-MARCA dragonfly-resolver/program/backup-identifiers.py#P06-main
if __name__ == "__main__":
    sys.exit(main())
