#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 18 | dragonfly-resolver/program/test_adversarial.py | teste dgfly | estado: teste
# Resumo: provas adversariais falhas auditoria
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/test_adversarial.py#P01-falhas | parte Falhas | linha 0027
#   entrada: casos ruins | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_adversarial.py#P02-main | parte main | linha 0181
#   entrada: casos ruins | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Provas adversariais das falhas 1-9 da auditoria (2026-12-21)."""
import json, tempfile, threading, unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import resolver as R


# INDICE-MARCA dragonfly-resolver/program/test_adversarial.py#P01-falhas
class Falhas(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def mk(self, **kw): return R.Resolver(self.root, **kw)

    def test_1_concorrencia_50_todos_ficam(self):
        r = self.mk(limit_bytes=10_000_000)
        with ThreadPoolExecutor(25) as ex:
            out = list(ex.map(lambda i: r.register(f"https://example.org/c{i}"),
                              range(50)))
        self.assertEqual(len({o["code"] for o in out}), 50)
        self.assertEqual(r.stats()["codes"], 50)
        for i, o in enumerate(out):
            self.assertEqual(r.resolve(o["code"])["url"],
                             f"https://example.org/c{i}")
        # duas instâncias no mesmo root, simultâneo
        r2 = self.mk(limit_bytes=10_000_000)
        with ThreadPoolExecutor(20) as ex:
            futs = [ex.submit((r if i % 2 else r2).register,
                              f"https://example.org/d{i}") for i in range(40)]
            out2 = [f.result() for f in futs]
        self.assertEqual(len({o["code"] for o in out2}), 40)
        self.assertEqual(self.mk(limit_bytes=10_000_000).stats()["codes"], 90)

    def test_2_import_perigoso_e_conflito(self):
        r = self.mk()
        for bad in ({"AAAAAAAAAAAA": "javascript:alert(1)"},
                    {"AAAAAAAAAAAA": "http://localhost/admin"},
                    {"AAAAAAAAAAAA": "https://127.0.0.1/x"}):
            with self.assertRaises(R.ImportConflict):
                r.import_legacy(bad)
        self.assertEqual(r.stats()["codes"], 0)  # nada entrou
        r.import_legacy({"AAAAAAAAAAAA": "https://example.org/a"})
        with self.assertRaises(R.ImportConflict):  # conflito acusado
            r.import_legacy({"AAAAAAAAAAAA": "https://example.org/outra"})
        self.assertEqual(r.resolve("Dragonfly-AAAAAAAAAAAA")["url"],
                         "https://example.org/a")  # original intacto

    def test_3_xss_recusado_e_pagina_sem_innerhtml(self):
        r = self.mk()
        for bad in ('https://example.org/"><svg onload=alert(1)>',
                    "https://example.org/a b", "https://example.org/<x>"):
            with self.assertRaises(R.InvalidURL):
                r.register(bad)
        html = Path(__file__).with_name("index.html").read_text()
        self.assertNotIn("innerHTML", html)
        self.assertIn("textContent", html)

    def test_4_ip_disfarcado_recusado(self):
        r = self.mk()
        for bad in ("https://127.1/", "https://10.1/", "https://0177.0.0.1/",
                    "https://0x7f.0.0.1/", "https://2130706433/",
                    "https://192.168.0.1/", "https://[::1]/",
                    "https://[fe80::1]/"):
            with self.assertRaises(R.InvalidURL, msg=bad):
                r.register(bad)
        ok = r.register("https://[2606:4700:4700::1111]/dns")  # IPv6 público
        self.assertEqual(r.resolve(ok["code"])["url"],
                         "https://[2606:4700:4700::1111]/dns")

    def test_5_corrompido_duplicado_orfao_acusados(self):
        r = self.mk(); a = r.register("https://example.org/a")
        shard = self.root / "data" / a["shard"]
        f = next(shard.glob("codes*.json")); good = f.read_text()
        f.write_text("{quebrado")
        with self.assertRaises(R.CorruptData):
            self.mk()
        f.write_text(good)
        # duplicado em outra pasta: acusa, não resolve ambíguo
        dup = self.root / "data" / "shard-0002"; dup.mkdir()
        (dup / "codes-0001.json").write_text(
            json.dumps({a["code"]: "https://example.org/outra"}))
        with self.assertRaises((R.DuplicateCode, R.CorruptData)):
            self.mk()
        # órfã válida (fora do manifest): adotada e recuperada
        (dup / "codes-0001.json").write_text(
            json.dumps({"Dragonfly-BBBBBBBBBBBB": "https://example.org/b"}))
        r2 = self.mk()
        self.assertIn("shard-0002", r2.recovered_shards)
        self.assertEqual(r2.resolve("Dragonfly-BBBBBBBBBBBB")["url"],
                         "https://example.org/b")
        # manifest corrompido acusa
        (self.root / "manifest.json").write_text("lixo")
        with self.assertRaises(R.CorruptData):
            self.mk()

    def test_6_limite_respeitado_e_numeracao_sem_duplicar(self):
        r = self.mk(limit_bytes=460)
        for i in range(30):
            r.register(f"https://example.org/item-{i}")
        st = r.stats()
        for n, b in st["bytes_per_shard"].items():
            self.assertLessEqual(b, 460, f"{n}={b}")
        self.assertEqual(len(st["shards"]), len(set(st["shards"])))
        self.assertEqual(st["codes"], 30)
        # buraco na numeração não duplica: apaga shard do meio do manifest
        # (pasta continua em disco e é readotada; próximo número = maior+1)
        names = st["shards"]
        (self.root / "manifest.json").write_text(
            json.dumps({"shards": [names[0], names[-1]]}))
        r2 = self.mk(limit_bytes=460)
        for i in range(30, 45):
            r2.register(f"https://example.org/item-{i}")
        st2 = r2.stats()
        self.assertEqual(len(st2["shards"]), len(set(st2["shards"])))
        self.assertEqual(st2["codes"], 45)

    def test_7_teto_url_e_limite_cadastro(self):
        r = self.mk(daily_limit=3)
        with self.assertRaises(R.InvalidURL):
            r.register("https://example.org/" + "a" * 200_000)
        for i in range(3):
            r.register(f"https://example.org/l{i}")
        with self.assertRaises(R.RateLimited):
            r.register("https://example.org/l3")
        # existente continua devolvendo mesmo código (não conta no teto)
        self.assertTrue(r.register("https://example.org/l0")["existing"])

    def test_8_variacoes_e_porta_invalida(self):
        r = self.mk()
        a = r.register("https://EXAMPLE.org:443/A#frag")
        b = r.register("https://example.org/%41")
        self.assertEqual(a["code"], b["code"])  # mesma URL normalizada
        c = r.register("https://münchen.de/x")
        d = r.register("https://xn--mnchen-3ya.de/x")
        self.assertEqual(c["code"], d["code"])  # IDNA
        for bad in ("https://example.org:99999/", "https://example.org:abc/"):
            with self.assertRaises(R.InvalidURL, msg=bad):
                r.register(bad)

    def test_9_formato_existente_avisado(self):
        r = self.mk()
        a = r.register("https://example.org/fmt")
        b = r.register("https://example.org/fmt", fmt="FLY~")
        self.assertEqual(a["code"], b["code"])       # não troca código
        self.assertTrue(b["existing"])
        self.assertFalse(b["format_matches"])        # mas avisa
        self.assertEqual(b["requested_format"], "FLY~")

    def test_10_arquivos_menores_dentro_do_shard(self):
        r = self.mk(limit_bytes=10_000_000, file_limit_bytes=400)
        for i in range(30):
            r.register(f"https://example.org/chunk-{i}")
        files = list((self.root / "data").rglob("codes*.json"))
        self.assertGreater(len(files), 3)
        for f in files:
            self.assertLessEqual(f.stat().st_size, 400, str(f))
        self.assertEqual(r.stats()["codes"], 30)
        self.assertEqual(len(r.stats()["shards"]), 1)  # shard não virou à toa


# INDICE-MARCA dragonfly-resolver/program/test_adversarial.py#P02-main
if __name__ == "__main__":
    unittest.main(verbosity=2)
