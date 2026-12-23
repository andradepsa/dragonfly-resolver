#!/usr/bin/env python3
"""Teste isolado: limite baixo, poucos codigos, backup pequeno.
Prova pasta cheia -> proxima pasta, velha intacta, nao duplica, conflito
recusado, codigo resolve; backup snapshot+hash, sem duplicar identico e
sem apagar historico quando entra codigo novo."""
import importlib.util, io, json, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
def load(name, file):
    s = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
mod = load("copy_codes", "copy-dragonfly-codes.py")
bak = load("backup_ids", "backup-identifiers.py")
def fake(payload):
    return lambda req, timeout=60: io.BytesIO(payload)
p = mod.papers(2, opener=fake(json.dumps([
    {"code": "j4Ce32soxrpe", "slug": "gaze-x", "base": "https://d-fly.pages.dev"},
    {"code": "RmaciUFmkAHg", "slug": "signed-y", "base": "https://d-fly.pages.dev"}]).encode()))
assert p == {"Dragonfly-j4Ce32soxrpe": "https://d-fly.pages.dev/articles/gaze-x/",
             "Dragonfly-RmaciUFmkAHg": "https://d-fly.pages.dev/articles/signed-y/"}, p
xml = ("<urlset><loc>https://www.matematico10.com.br/atividades/6-ano/matematica/a.html</loc>"
       "<loc>https://www.matematico10.com.br/sobre.html</loc></urlset>").encode()
c = mod.central(5, opener=fake(xml))
assert list(c.values()) == ["https://www.matematico10.com.br/atividades/6-ano/matematica/a.html"], c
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
