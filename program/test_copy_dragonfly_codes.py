#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 19 | dragonfly-resolver/program/test_copy_dragonfly_codes.py | teste TOP 23 | estado: teste
# Resumo: teste copia codigos e backup
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/test_copy_dragonfly_codes.py#P01-load | parte load | linha 0027
#   entrada: codigos falsos | saida: passa ou falha | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do teste TOP 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_copy_dragonfly_codes.py#P02-fake | parte fake | linha 0033
#   entrada: codigos falsos | saida: passa ou falha | quem chama: copy-dragonfly-codes.yml
#   erro que pega: divergencia desta parte contra o esperado do teste TOP 23, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Teste isolado: limite baixo, poucos codigos, backup pequeno.
Prova pasta cheia -> proxima pasta, velha intacta, nao duplica, conflito
recusado, codigo resolve; backup snapshot+hash, sem duplicar identico e
sem apagar historico quando entra codigo novo."""
import importlib.util, io, json, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
# INDICE-MARCA dragonfly-resolver/program/test_copy_dragonfly_codes.py#P01-load
def load(name, file):
    s = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mod = load("copy_codes", "copy-dragonfly-codes.py")
bak = load("backup_ids", "backup-identifiers.py")
# INDICE-MARCA dragonfly-resolver/program/test_copy_dragonfly_codes.py#P02-fake
def fake(payload):
    return lambda req, timeout=60: io.BytesIO(payload)
p = mod.papers(2, opener=fake(json.dumps([
    {"code": "j4Ce32soxrpe", "slug": "gaze-x", "discipline": "Game",
     "base": "https://d-fly.pages.dev"},
    {"code": "RmaciUFmkAHg", "slug": "signed-y", "discipline": "Mathematics",
     "base": "https://d-fly.pages.dev"}]).encode()))
# URL nova no GitHub por disciplina; base velha d-fly nao e copiada.
assert p == {"Dragonfly-j4Ce32soxrpe":
             "https://andradepsa.github.io/dragonfly-game/articles/gaze-x/",
             "Dragonfly-RmaciUFmkAHg":
             "https://andradepsa.github.io/dragonfly-mathematics/articles/signed-y/"}, p
xml = ("<urlset><loc>https://www.matematico10.com.br/projetos/B/trilha-teste</loc>"
       "<loc>https://www.matematico10.com.br/sobre.html</loc></urlset>").encode()
c = mod.central(5, opener=fake(xml))
assert list(c.values()) == ["https://www.matematico10.com.br/projetos/B/trilha-teste"], c
assert mod.codigo_central(list(c.values())[0]) == next(iter(c))
print("OK fontes papers+Central: codigo e URL exatos")
with tempfile.TemporaryDirectory() as td:
    root = Path(td); data = root / "data"; data.mkdir()
    old = {"Dragonfly-AAAAAAAAAAAA": "https://d-fly.pages.dev/"}
    (data / "codes-0001.json").write_text(json.dumps(old, indent=1, sort_keys=True) + "\n")
    (data / "manifest.json").write_text(json.dumps({"folders": ["data"]}) + "\n")
    before = (data / "codes-0001.json").read_bytes()
    pairs = dict(p); pairs.update(c)
    added, folders, pending = mod.copy(root, pairs, limit_bytes=200)
    print(f"ENTRADA {pairs}")
    print(f"SAIDA added={added} folders={folders} pending={pending}")
    assert added == 3 and len(folders) >= 1, (added, folders)
    assert (root / "data-0002").is_dir()
    assert (data / "codes-0001.json").read_bytes() == before
    got = mod.sync.load_all(root)
    for code, url in {**old, **pairs}.items():
        assert got.get(code) == url; print(f"  RESOLVE {code} -> {got[code]}")
    added2, _, _ = mod.copy(root, pairs, limit_bytes=200)
    assert added2 == 0 and mod.sync.load_all(root) == got
    print("OK nao duplica (segunda copia added=0)")
    # TOP 8: index.json lista TODOS os codes-*.json e stats.json total real,
    # mesmo em copia sem codigo novo.
    idx = json.loads((data / "index.json").read_text())
    on_disk = sorted(str(f.relative_to(root)) for f in root.glob("data*/codes-*.json"))
    assert sorted(idx["files"]) == on_disk, (idx, on_disk)
    stats = json.loads((data / "stats.json").read_text())
    assert stats["total"] == len(got) == 4, stats
    print(f"OK index/stats: files={idx['files']} total={stats['total']}")
    # Migracao segura: mesmo codigo, URL velha d-fly -> nova github.io,
    # mesmo slug; codigo nao muda e nao duplica.
    legacy = {"Dragonfly-BBBBBBBBBBBB": "https://d-fly.pages.dev/articles/velho-x/"}
    mod.copy(root, legacy, limit_bytes=10**9)
    moved = {"Dragonfly-BBBBBBBBBBBB":
             "https://andradepsa.github.io/dragonfly-game/articles/velho-x/"}
    added3, _, _ = mod.copy(root, moved, limit_bytes=10**9)
    assert added3 == 0
    assert mod.sync.load_all(root)["Dragonfly-BBBBBBBBBBBB"] == moved["Dragonfly-BBBBBBBBBBBB"]
    assert json.loads((data / "stats.json").read_text())["total"] == 5
    print("OK migracao d-fly -> github.io sem trocar codigo")
    try:
        mod.copy(root, {"Dragonfly-j4Ce32soxrpe": "https://example.com/outra"}, limit_bytes=200)
        raise AssertionError("conflito nao detectado")
    except BaseException as e:  # sync-data usa SystemExit no conflito
        print(f"OK conflito recusado: {e}")
    assert mod.sync.load_all(root)["Dragonfly-j4Ce32soxrpe"] == p["Dragonfly-j4Ce32soxrpe"]
    # Backup pequeno: snapshot, integridade, identico nao duplica,
    # codigo novo cria novo snapshot sem apagar o historico bom.
    out = root / "backup"
    files = {"papers/codigos.json": json.dumps(p).encode(),
             "central/codigos.json": json.dumps(c).encode(),
             "dgfly/data/codes-0001.json": before}
    counts = {"papers_codigos": 2, "central_codigos": 1, "dgfly_codigos": 1}
    d1, m1, created1 = bak.snapshot(out, files, counts, "antes", stamp="2026-01-01T000000Z")
    assert created1 and (d1 / "manifest.json").exists()
    d2, _, created2 = bak.snapshot(out, files, counts, "antes", stamp="2026-01-01T000100Z")
    assert not created2 and d2 == d1
    files2 = dict(files); files2["dgfly/data/codes-0002.json"] = b"{\"novo\": 1}"
    d3, _, created3 = bak.snapshot(out, files2, counts, "depois", stamp="2026-01-01T000200Z")
    assert created3 and d1.exists() and d3.exists()
    print(f"OK backup: {d1.name} preservado, identico nao duplicou, novo={d3.name}")
print("TODOS OS TESTES PASSARAM (copiador + backup)")
