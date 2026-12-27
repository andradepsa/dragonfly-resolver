#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 20 | dragonfly-resolver/program/test_github_rollover.py | teste dgfly | estado: teste
# Resumo: teste real virada pasta GitHub
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P01-test-repo-name | parte test_repo_name | linha 0071
#   entrada: 300 registros | saida: repo teste novo | quem chama: test-rollover.yml manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P02-github | parte GitHub | linha 0082
#   entrada: 300 registros | saida: repo teste novo | quem chama: test-rollover.yml manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P03-simulated-github | parte simulated_github | linha 0171
#   entrada: 300 registros | saida: repo teste novo | quem chama: test-rollover.yml manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P04-main | parte main | linha 0213
#   entrada: 300 registros | saida: repo teste novo | quem chama: test-rollover.yml manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P05-main | parte main | linha 0280
#   entrada: 300 registros | saida: repo teste novo | quem chama: test-rollover.yml manual
#   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Real GitHub rollover test Paulo asked for.

300 test registrations, limit lowered to 3000 bytes (real limit: 1 GB).
When a data folder fills, the next folder is created automatically and,
for each new folder, a REAL test repository is created on GitHub through
the API with GH_PAT from the environment:
  dragonfly-resolver-data-test-0002, -0003, ...
(test names on purpose: production numbering is not polluted; the
production dragonfly-resolver-data-0002 already exists, created by hand.)
The little data file (only code + URL) is written into each test
repository through the contents API. Idempotent: an existing test
repository/file is reused and merged, nothing is ever deleted.

Without GH_PAT it runs the same flow against a simulated GitHub API and
says so clearly (local proof only). The GitHub workflow sets
REQUIRE_GH_PAT=1, so there a missing secret fails instead of simulating.
"""
import base64, importlib.util, io, json, os, re, secrets, shutil, string
import sys, tempfile, time, urllib.error, urllib.request

spec = importlib.util.spec_from_file_location(
    "sync", os.path.join(os.path.dirname(__file__), "sync-data.py"))
sync = importlib.util.module_from_spec(spec); spec.loader.exec_module(sync)

OWNER = "andradepsa"
# Naming pattern (Paulo, 2026-12-21): parent dragonfly-resolver; data
# children dragonfly-resolver-data-0002, -0003, ... In this TEST the
# children are dragonfly-resolver-data-test-0002, -0003, ... so the
# production sequence is never polluted. No other name is allowed.
PARENT = "dragonfly-resolver"
TEST_REPO = re.compile(r"^dragonfly-resolver-data-test-\d{4}$")


# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P01-test-repo-name
def test_repo_name(n):
    name = f"{PARENT}-data-test-{n:04d}"
    assert TEST_REPO.match(name), f"name outside the pattern: {name}"
    return name
LIMIT = 3000          # lowered only for this test; real limit is 1 GB
COUNT = 300
CREATE_PAUSE = 60  # one child per minute (Paulo)
ALPHABET = string.ascii_letters + string.digits


# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P02-github
class GitHub:
    """Minimal API client; opener is injectable for local simulation."""

    def __init__(self, token, opener=urllib.request.urlopen,
                 sleeper=time.sleep):
        self.token, self.opener, self.sleeper = token, opener, sleeper
        self.created = 0

    def call(self, method, path, body=None):
        req = urllib.request.Request(
            "https://api.github.com" + path, method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers={"Authorization": f"Bearer {self.token}",
                     "Accept": "application/vnd.github+json",
                     "User-Agent": sync.USER_AGENT,
                     "Content-Type": "application/json"})
        wait = 5
        for attempt in range(6):
            try:
                with self.opener(req, timeout=30) as r:
                    return r.status, json.load(r)
            except urllib.error.HTTPError as e:
                body = json.load(e) if e.fp else {}
                if e.code not in (403, 429) or attempt == 5:
                    return e.code, body
                retry = e.headers.get("Retry-After") if e.headers else None
                pause = min(int(retry), 120) if str(retry).isdigit() else wait
                print(f"HTTP {e.code} (secondary limit?): waiting "
                      f"{pause}s, retrying same request")
                self.sleeper(pause); wait = min(wait * 2, 60)

    def ensure_repo(self, name):
        if self.repo_exists(name):
            return "already existed, reused"
        if self.created:  # fixed pause between one child and the next
            print(f"waiting {CREATE_PAUSE}s before creating {name}")
            self.sleeper(CREATE_PAUSE)
        status, _ = self.call("POST", "/user/repos",
                              {"name": name, "private": False,
                               "description": "Dragonfly Resolver data "
                                              "rollover TEST - code and "
                                              "URL only."})
        if status == 201:
            self.created += 1
            return "created"
        if status == 422:  # already exists: reuse, never delete
            status, _ = self.call("GET", f"/repos/{OWNER}/{name}")
            if status == 200:
                return "already existed, reused"
        raise SystemExit(f"FAIL: could not create/see repository {name} "
                         f"(HTTP {status})")

    def repo_exists(self, name):
        return self.call("GET", f"/repos/{OWNER}/{name}")[0] == 200

    def write_data_file(self, repo, entries):
        """Merge entries into codes-0001.json in the repo (code+URL only)."""
        path = f"/repos/{OWNER}/{repo}/contents/codes-0001.json"
        status, cur = self.call("GET", path)
        merged, sha = {}, None
        if status == 200:
            sha = cur["sha"]
            merged = json.loads(base64.b64decode(cur["content"]))
            for code, url in entries.items():
                if code in merged and merged[code] != url:
                    raise SystemExit(f"FAIL: conflict for {code} in {repo}")
        merged.update(entries)
        body = {"message": "Rollover test data (code + URL only)",
                "content": base64.b64encode(json.dumps(
                    merged, sort_keys=True,
                    separators=(",", ":")).encode() + b"\n").decode()}
        if sha:
            body["sha"] = sha
        status, _ = self.call("PUT", path, body)
        if status not in (200, 201):
            raise SystemExit(f"FAIL: writing data file in {repo} "
                             f"(HTTP {status})")
        return merged

    def read_data_file(self, repo):
        status, cur = self.call(
            "GET", f"/repos/{OWNER}/{repo}/contents/codes-0001.json")
        if status != 200:
            raise SystemExit(f"FAIL: reading data file in {repo} "
                             f"(HTTP {status})")
        return json.loads(base64.b64decode(cur["content"]))


# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P03-simulated-github
def simulated_github():
    """In-memory GitHub API stand-in for local runs without a token."""
    repos = {}

    def opener(req, timeout=30):
        path = req.full_url.replace("https://api.github.com", "")
        body = json.loads(req.data) if req.data else {}
        def reply(status, obj):
            raw = json.dumps(obj).encode()
            if status >= 400:
                raise urllib.error.HTTPError(req.full_url, status, "", {},
                                             io.BytesIO(raw))
            resp = io.BytesIO(raw); resp.status = status
            return resp
        if req.method == "POST" and path == "/user/repos":
            if body["name"] in repos:
                return reply(422, {"message": "already exists"})
            repos[body["name"]] = {}
            return reply(201, {"full_name": f"{OWNER}/{body['name']}"})
        parts = path.strip("/").split("/")
        repo = parts[2] if len(parts) > 2 else ""
        if req.method == "GET" and len(parts) == 3:
            return reply(200, {"full_name": f"{OWNER}/{repo}"}) \
                if repo in repos else reply(404, {})
        if path.endswith("/contents/codes-0001.json"):
            if req.method == "GET":
                if "codes-0001.json" not in repos.get(repo, {}):
                    return reply(404, {})
                content = repos[repo]["codes-0001.json"]
                return reply(200, {"sha": "sim",
                                   "content": base64.b64encode(
                                       content).decode()})
            if req.method == "PUT":
                repos.setdefault(repo, {})["codes-0001.json"] = \
                    base64.b64decode(body["content"])
                return reply(201, {})
        return reply(404, {})

    return GitHub("simulated", opener, sleeper=lambda s: None)


# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P04-main
def main():
    token = os.environ.get("GH_PAT", "")
    if not token and os.environ.get("REQUIRE_GH_PAT"):
        raise SystemExit("FAIL: GH_PAT secret is missing")
    gh = GitHub(token) if token else simulated_github()
    print("MODE:", "REAL GitHub API" if token else
          "SIMULATION (no GH_PAT; local proof only)")
    print(f"registrations={COUNT} test limit={LIMIT} bytes "
          f"(real limit 1 GB)")

    entries = {}
    while len(entries) < COUNT:
        code = "Dragonfly-" + "".join(secrets.choice(ALPHABET)
                                      for _ in range(12))
        entries[code] = f"https://example.com/rollover-test-{len(entries)}"

    root = tempfile.mkdtemp(prefix="github-rollover-test-")
    try:
        os.makedirs(os.path.join(root, "data"))
        with open(os.path.join(root, "data", "codes-0001.json"), "w") as f:
            f.write("{}\n")
        # token="" here: sync-data must NOT create production-named
        # repositories in this test; test repositories are made below.
        added, created, _ = sync.merge(root, entries, limit=LIMIT, token="")
        dirs = sync.data_dirs(root)
        print(f"added={added} folders="
              f"{[os.path.basename(d) for _, d in dirs]}")
        assert added == COUNT and len(dirs) >= 3, \
            "next data folders were not created automatically"

        # Each new folder -> real test repository + little data file.
        written = {}
        for n, d in dirs:
            folder_entries = {}
            for name in sorted(os.listdir(d)):
                with open(os.path.join(d, name)) as f:
                    folder_entries.update(json.load(f))
            if n == 1:
                written.update(folder_entries)  # original project folder
                continue
            repo = test_repo_name(n)
            print(f"folder {os.path.basename(d)} -> {repo}: "
                  f"{gh.ensure_repo(repo)}")
            gh.write_data_file(repo, folder_entries)
            written.update(gh.read_data_file(repo))

        # Verification: repositories exist, nothing lost, resolves.
        for n, _ in dirs:
            if n > 1:
                repo = test_repo_name(n)
                assert gh.repo_exists(repo), f"{repo} does not exist"
                print(f"verified repository exists: {OWNER}/{repo}")
        present = {c: u for c, u in written.items() if c in entries}
        assert present == entries, \
            f"loss in rollover: {len(present)}/{COUNT} present"
        first, last = sorted(entries)[0], sorted(entries)[-1]
        assert sync.resolve(root, first) == entries[first]
        assert written[last] == entries[last]
        print(f"first code resolves: {first} -> {entries[first]}")
        print(f"last code resolves:  {last} -> {entries[last]}")
        print(f"OK: {COUNT}/{COUNT} registrations, automatic new "
              f"folders and test repositories, no loss")
    finally:
        shutil.rmtree(root)


# INDICE-MARCA dragonfly-resolver/program/test_github_rollover.py#P05-main
if __name__ == "__main__":
    main()
