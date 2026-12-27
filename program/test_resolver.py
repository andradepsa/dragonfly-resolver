#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 21 | dragonfly-resolver/program/test_resolver.py | teste dgfly | estado: teste
# Resumo: provas cadastro e recuperacao
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P01-cadastrorecuperacao | parte CadastroRecuperacao | linha 0038
#   entrada: URL falsa | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P02-pastaautomatica | parte PastaAutomatica | linha 0095
#   entrada: URL falsa | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P03-servidorlocal | parte ServidorLocal | linha 0156
#   entrada: URL falsa | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P04-main | parte main | linha 0199
#   entrada: URL falsa | saida: passa ou falha | quem chama: manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Provas locais: cadastro, recuperação, formatos e pasta automática."""
import json, re, tempfile, threading, unittest, urllib.request, urllib.error
from pathlib import Path
import resolver as R


# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P01-cadastrorecuperacao
class CadastroRecuperacao(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.r = R.Resolver(self.tmp.name, limit_bytes=10_000_000)

    def tearDown(self): self.tmp.cleanup()

    def test_url_nova_e_mesma_url_mesmo_codigo(self):
        a = self.r.register("https://www.matematico10.com.br/")
        self.assertRegex(a["code"], r"^Dragonfly-[A-Za-z0-9]{12}$")
        self.assertFalse(a["existing"])
        b = self.r.register("https://www.matematico10.com.br/")
        self.assertEqual(a["code"], b["code"]); self.assertTrue(b["existing"])
        c = self.r.register("https://www.matematico10.com.br/outra")
        self.assertNotEqual(a["code"], c["code"])

    def test_recuperar(self):
        a = self.r.register("https://example.org/paper")
        hit = self.r.resolve(a["code"])
        self.assertEqual(hit["url"], "https://example.org/paper")

    def test_url_invalida(self):
        for bad in ("http://example.org/", "https://localhost/x",
                    "https://user:pass@example.org/", "not a url", "",
                    "https://d-fly.pages.dev/r/Dragonfly-AAAAAAAAAAAA",
                    "https://127.0.0.1/x"):
            with self.assertRaises(R.InvalidURL, msg=bad):
                self.r.register(bad)

    def test_codigo_inexistente_e_malformado(self):
        with self.assertRaises(R.CodeNotFound):
            self.r.resolve("Dragonfly-AAAAAAAAAAAA")
        for bad in ("Dragonfly-curto", "XXX-AAAAAAAAAAAA", "DRA@AAAAAAAAAAAA", ""):
            with self.assertRaises(R.InvalidCode, msg=bad):
                self.r.resolve(bad)

    def test_16_formatos_sem_quebrar_dragonfly(self):
        self.assertEqual(len(R.FORMATS), 16)
        for i, fmt in enumerate(R.FORMATS):
            r = self.r.register(f"https://example.org/f{i}", fmt=fmt)
            self.assertTrue(r["code"].startswith(fmt), r["code"])
            self.assertEqual(self.r.resolve(r["code"])["url"],
                             f"https://example.org/f{i}")
        # padrão continua Dragonfly-<12>
        r = self.r.register("https://example.org/padrao")
        self.assertRegex(r["code"], r"^Dragonfly-[A-Za-z0-9]{12}$")

    def test_importa_existente_sem_trocar(self):
        legacy = {"AM8Wg5yk0Vud": "https://d-fly.pages.dev/articles/x/"}
        out = self.r.import_legacy(legacy)
        self.assertEqual(out, {"added": 1, "skipped": 0})
        self.assertEqual(self.r.resolve("Dragonfly-AM8Wg5yk0Vud")["url"],
                         legacy["AM8Wg5yk0Vud"])
        self.assertEqual(self.r.import_legacy(legacy)["added"], 0)  # não duplica


# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P02-pastaautomatica
class PastaAutomatica(unittest.TestCase):
    def test_bate_limite_cria_pasta_e_continua(self):
        with tempfile.TemporaryDirectory() as tmp:
            created = []
            # limite pequeno simulando 1 GB: cada código ~90 bytes
            r = R.Resolver(tmp, limit_bytes=500,
                           on_new_shard=lambda n: created.append(n))
            codes = []
            for i in range(30):
                codes.append(r.register(f"https://example.org/item-{i}"))
            stats = r.stats()
            print("\nSTATS", json.dumps(stats))
            print("PASTAS CRIADAS", created)
            self.assertGreaterEqual(len(stats["shards"]), 3)
            self.assertEqual(created, stats["shards"])  # todas automáticas
            # nenhum código perdido nem duplicado; todos recuperam
            self.assertEqual(len({c["code"] for c in codes}), 30)
            self.assertEqual(stats["codes"], 30)
            for i, c in enumerate(codes):
                self.assertEqual(r.resolve(c["code"])["url"],
                                 f"https://example.org/item-{i}")
            # códigos existem dos dois lados (primeira e última pasta)
            self.assertEqual(codes[0]["shard"], "shard-0001")
            self.assertEqual(codes[-1]["shard"], stats["shards"][-1])
            # manifest em disco lista todas; reiniciar mantém tudo
            manifest = json.loads((Path(tmp) / "manifest.json").read_text())
            self.assertEqual(manifest["shards"], stats["shards"])
            r2 = R.Resolver(tmp, limit_bytes=500)
            self.assertEqual(r2.stats()["codes"], 30)
            self.assertEqual(r2.resolve(codes[0]["code"])["url"],
                             "https://example.org/item-0")
            # mesma URL depois da virada continua o mesmo código
            again = r2.register("https://example.org/item-0")
            self.assertEqual(again["code"], codes[0]["code"])
            self.assertTrue(again["existing"])

    def test_github_sem_token_limite_honesto(self):
        with self.assertRaises(RuntimeError):
            R.create_github_repo("dragonfly-resolver-teste", token="")

    def test_github_chamada_mock(self):
        calls = []
        class FakeResp:
            def __enter__(self): return self
            def __exit__(self, *a): pass
            def read(self): return b'{"full_name":"andradepsa/x"}'
        # json.load usa .read()
        import io
        def fake_opener(req):
            calls.append((req.full_url, req.get_method(),
                          json.loads(req.data)))
            return io.BytesIO(b'{"full_name":"andradepsa/x"}')
        out = R.create_github_repo("dragonfly-resolver-0002",
                                   token="TOKEN-DE-TESTE", opener=fake_opener)
        self.assertEqual(out["full_name"], "andradepsa/x")
        self.assertEqual(calls, [("https://api.github.com/user/repos", "POST",
                                  {"name": "dragonfly-resolver-0002",
                                   "private": False})])


# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P03-servidorlocal
class ServidorLocal(unittest.TestCase):
    def test_http_register_resolve_redirect(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = threading.Thread(target=R.serve, args=(tmp, 18765, 500),
                                 daemon=True)
            t.start()
            import time; time.sleep(0.5)
            base = "http://127.0.0.1:18765"
            req = urllib.request.Request(
                base + "/api/register",
                data=json.dumps({"url": "https://example.org/http"}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(resp.status, 201)
                code = json.load(resp)["code"]
            print("\nHTTP code", code)
            with urllib.request.urlopen(base + "/api/resolve/" + code) as resp:
                self.assertEqual(json.load(resp)["url"], "https://example.org/http")
            class NoRedirect(urllib.request.HTTPRedirectHandler):
                def redirect_request(self, *a, **k): return None
            opener = urllib.request.build_opener(NoRedirect)
            try:
                opener.open(base + "/r/" + code)
                self.fail("esperava 302")
            except urllib.error.HTTPError as e:
                self.assertEqual(e.code, 302)
                self.assertEqual(e.headers["Location"], "https://example.org/http")
            # inválida -> 400; inexistente -> 404
            bad = urllib.request.Request(
                base + "/api/register",
                data=json.dumps({"url": "http://example.org/"}).encode(),
                headers={"Content-Type": "application/json"}, method="POST")
            with self.assertRaises(urllib.error.HTTPError) as cm:
                urllib.request.urlopen(bad)
            self.assertEqual(cm.exception.code, 400)
            with self.assertRaises(urllib.error.HTTPError) as cm:
                urllib.request.urlopen(base + "/api/resolve/Dragonfly-AAAAAAAAAAAA")
            self.assertEqual(cm.exception.code, 404)
            with urllib.request.urlopen(base + "/") as resp:
                self.assertIn(b"Dragonfly Resolver", resp.read())


# INDICE-MARCA dragonfly-resolver/program/test_resolver.py#P04-main
if __name__ == "__main__":
    unittest.main(verbosity=2)
