#!/usr/bin/env python3
"""Teste local/isolado do copiador: limite baixo simulado, poucos codigos.
Prova: reconhece pasta cheia, cria a proxima pasta, escreve na nova sem
travar nem alterar a velha, nao duplica, conflito nao sobrescreve e o
codigo copiado resolve (load_all) para a URL exata."""
import importlib.util, io, json, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("copy_codes", HERE / "copy-dragonfly-codes.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)

def fake(payload):
    return lambda req, timeout=60: io.BytesIO(payload)

# Fontes: formato exato, sem trocar codigo
p = mod.papers(2, opener=fake(json.dumps([
    {"code": "j4Ce32soxrpe", "slug": "gaze-x", "base": "https://d-fly.pages.dev"},
    {"code": "RmaciUFmkAHg", "slug": "signed-y", "base": "https://d-fly.pages.dev"}]).encode()))
assert p == {"Dragonfly-j4Ce32soxrpe": "https://d-fly.pages.dev/articles/gaze-x/",
             "Dragonfly-RmaciUFmkAHg": "https://d-fly.pages.dev/articles/signed-y/"}, p
xml = ("<urlset><loc>https://www.matematico10.com.br/atividades/6-ano/matematica/a.html</loc>"
       "<loc>https://www.matematico10.com.br/sobre.html</loc></urlset>").encode()
c = mod.central(5, opener=fake(xml))
assert list(c.values()) == ["https://www.matematico10.com.br/atividades/6-ano/matematica/a.html"], c
code_central = next(iter(c))
assert code_central.startswith("Dragonfly-") and len(code_central) == 22
assert mod.codigo_central(list(c.values())[0]) == code_central  # deterministico
print("OK fontes papers+Central: codigo e URL exatos")

with tempfile.TemporaryDirectory() as td:
    root = Path(td); data = root / "data"; data.mkdir()
    old = {"Dragonfly-AAAAAAAAAAAA": "https://d-fly.pages.dev/"}
    (data / "codes-0001.json").write_text(json.dumps(old, indent=1, sort_keys=True) + "\n")
    (data / "manifest.json").write_text(json.dumps({"folders": ["data"]}) + "\n")
    before = (data / "codes-0001.json").read_bytes()
    pairs = dict(p); pairs.update(c)
    # Limite baixo simulado: pasta data ja esta cheia para este limite.
    added, folders, pending = mod.copy(root, pairs, limit_bytes=200)
    print(f"ENTRADA {pairs}")
    print(f"SAIDA added={added} folders={folders} pending={pending} "
          f"pastas={sorted(d.name for d in root.iterdir())}")
    assert added == 3 and folders >= 1, (added, folders)
    assert (root / "data-0002").is_dir(), "proxima pasta nao criada"
    assert (data / "codes-0001.json").read_bytes() == before, "pasta velha alterada"
    got = mod.sync.load_all(root)
    for code, url in {**old, **pairs}.items():
        assert got.get(code) == url, (code, got.get(code), url)
        print(f"  RESOLVE {code} -> {got[code]}")
    # Nao duplica: segunda copia identica adiciona 0
    added2, _, _ = mod.copy(root, pairs, limit_bytes=200)
    assert added2 == 0 and mod.sync.load_all(root) == got, added2
    print("OK nao duplica (segunda copia added=0)")
    # Conflito: mesmo codigo, outra URL -> erro, original preservado
    try:
        mod.copy(root, {"Dragonfly-j4Ce32soxrpe": "https://example.com/outra"}, limit_bytes=200)
        raise AssertionError("conflito nao detectado")
    except Exception as e:
        print(f"OK conflito recusado: {e}")
    assert mod.sync.load_all(root)["Dragonfly-j4Ce32soxrpe"] == p["Dragonfly-j4Ce32soxrpe"]
print("TODOS OS TESTES DO COPIADOR PASSARAM")
