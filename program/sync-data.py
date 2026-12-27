#!/usr/bin/env python3
# INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
# AUX 15 | dragonfly-resolver/program/sync-data.py | dgfly | estado: usado
# Resumo: junta export na pasta data, virada 1 GB
# Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P01-repo-name | parte repo_name | linha 0112
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P02-data-dirs | parte data_dirs | linha 0117
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P03-dir-name | parte dir_name | linha 0130
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P04-load-all | parte load_all | linha 0135
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P05-resolve | parte resolve | linha 0147
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P06-folder-bytes | parte folder_bytes | linha 0152
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P07-ensure-github-repo | parte ensure_github_repo | linha 0158
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P08-is-url-migration | parte _is_url_migration | linha 0216
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P09-write-index-stats | parte write_index_stats | linha 0228
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P10-merge | parte merge | linha 0266
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P11-fetch-export | parte fetch_export | linha 0339
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P12-main | parte main | linha 0350
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P13-main | parte main | linha 0363
#   entrada: export Worker | saida: data codes json | quem chama: sync-data.yml e copy codes
#   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
#   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
#   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
#   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
# INDICE-MARCAS-FIM
"""Merge the worker /export into the data folders. Only code + URL.

Growth rule (Paulo): the program stays in the original project; only the
data moves. A data folder holds up to LIMIT bytes (1 GB). When it fills,
the next data folder is created (data-0002/, data-0003/, ...) and new
codes keep being written there. In production each new data folder is a
new GitHub repository (dragonfly-resolver-data-0002, ...) created through
the API when GITHUB_TOKEN is present; without a token only the local
folder is created and the pending repository is reported, never faked.
Never deletes an existing code; a code pointing elsewhere fails.
"""
import datetime, json, os, re, sys, time, urllib.error, urllib.request

CODE = re.compile(r"^(?:Dragonfly-|(?:DRA|GON|FLY|DRAGONFLY)[-_.~])[A-Za-z0-9]{12}$")
LIMIT = int(os.environ.get("DATA_LIMIT_BYTES", 1_000_000_000))  # 1 GB
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
# Naming pattern (Paulo, 2026-12-21): parent dragonfly-resolver; data
# children dragonfly-resolver-data-0002, -0003, -0004, ... always
# parent name + "data" + 4-digit sequence number.
PARENT = "dragonfly-resolver"
OWNER = "andradepsa"
CREATE_PAUSE = 60  # one child per minute (Paulo)
_created = 0  # children created in this run
USER_AGENT = "dragonfly-resolver-sync/1.0 (+https://github.com/andradepsa/dragonfly-resolver)"


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P01-repo-name
def repo_name(n):
    return f"{PARENT}-data-{n:04d}"


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P02-data-dirs
def data_dirs(root):
    """data/, data-0002/, data-0003/, ... in order (existing ones)."""
    dirs = []
    if os.path.isdir(os.path.join(root, "data")):
        dirs.append((1, os.path.join(root, "data")))
    for name in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        m = re.fullmatch(r"data-(\d{4})", name)
        if m and os.path.isdir(os.path.join(root, name)):
            dirs.append((int(m.group(1)), os.path.join(root, name)))
    return sorted(dirs)


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P03-dir-name
def dir_name(n):
    return "data" if n == 1 else f"data-{n:04d}"


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P04-load-all
def load_all(root):
    """Every code + URL from every data folder. Source of truth."""
    out = {}
    for _, d in data_dirs(root):
        for name in sorted(os.listdir(d)):
            if re.fullmatch(r"codes-\d{4}\.json", name):
                with open(os.path.join(d, name)) as f:
                    out.update(json.load(f))
    return out


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P05-resolve
def resolve(root, code):
    return load_all(root).get(code)


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P06-folder-bytes
def folder_bytes(d):
    return sum(os.path.getsize(os.path.join(d, n)) for n in os.listdir(d)
               if re.fullmatch(r"codes-\d{4}\.json", n))


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P07-ensure-github-repo
def ensure_github_repo(n, token=None, opener=urllib.request.urlopen,
                       sleeper=time.sleep):
    """Create dragonfly-resolver-data-000N on GitHub (same name always).
    Existing repository is reused. HTTP 403/429 (GitHub secondary rate
    limit when creating repositories in sequence): wait with a growing
    pause (Retry-After if sent) and retry; never invent another name.
    Without a token returns None; caller reports it as pending."""
    token = token if token is not None else (
        os.environ.get("GH_PAT", "") or os.environ.get("GITHUB_TOKEN", ""))
    if not token:
        return None
    name = repo_name(n)
    headers = {"Authorization": f"Bearer {token}",
               "Accept": "application/vnd.github+json",
               "User-Agent": USER_AGENT,
               "Content-Type": "application/json"}

    def call(method, path, body=None):
        req = urllib.request.Request(
            "https://api.github.com" + path, method=method,
            data=json.dumps(body).encode() if body is not None else None,
            headers=headers)
        try:
            with opener(req, timeout=30) as r:
                return r.status, json.load(r), None
        except urllib.error.HTTPError as e:
            return e.code, {}, e.headers

    global _created
    wait = 5
    for attempt in range(6):
        status, _, _ = call("GET", f"/repos/{OWNER}/{name}")
        if status == 200:
            return {"name": name, "already_existed": True}
        if _created and attempt == 0:  # fixed pause between children
            print(f"waiting {CREATE_PAUSE}s before creating {name}")
            sleeper(CREATE_PAUSE)
        status, body, hdrs = call("POST", "/user/repos",
                                  {"name": name, "private": False})
        if status in (200, 201):
            _created += 1
            return body
        if status == 422:  # already exists: reuse it
            return {"name": name, "already_existed": True}
        if status not in (403, 429) or attempt == 5:
            raise SystemExit(f"FAIL: could not create/see repository "
                             f"{name} (HTTP {status})")
        retry = hdrs.get("Retry-After") if hdrs else None
        pause = min(int(retry), 120) if str(retry).isdigit() else wait
        print(f"HTTP {status} creating {name}: waiting {pause}s, "
              f"retrying same name")
        sleeper(pause); wait = min(wait * 2, 60)


OLD_ARTICLE = re.compile(r"^https://d-fly\.pages\.dev/articles/([^/]+)/$")


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P08-is-url-migration
def _is_url_migration(old, new):
    """Same paper, new home: d-fly.pages.dev/articles/<slug>/ ->
    andradepsa.github.io/dragonfly-<disciplina>/articles/<slug>/.
    Only this exact move may rewrite an existing code's URL; the code
    itself never changes. Any other conflict still fails."""
    m = OLD_ARTICLE.match(str(old))
    return bool(m) and bool(re.fullmatch(
        r"https://andradepsa\.github\.io/dragonfly-[a-z-]+/articles/"
        + re.escape(m.group(1)) + r"/", str(new)))


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P09-write-index-stats
def write_index_stats(root):
    """Regenerate data/index.json + data/stats.json from the codes-*.json
    actually on disk (TOP 8). The page reads only the files listed in
    index.json and shows stats.json total, so every merge must refresh
    both, even when no new code was added. Writes only on real change
    (file list or total), so unchanged runs produce no commit."""
    files, codes = [], set()
    for _, d in data_dirs(root):
        for name in sorted(os.listdir(d)):
            if re.fullmatch(r"codes-\d{4}\.json", name):
                files.append(os.path.relpath(os.path.join(d, name), root)
                             .replace(os.sep, "/"))
                with open(os.path.join(d, name)) as f:
                    codes.update(json.load(f))
    data = os.path.join(root, "data")
    os.makedirs(data, exist_ok=True)
    now = datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y-%m-%dT%H:%M:%SZ")
    for fname, payload, key in (
            ("index.json", {"files": files, "updated": now}, "files"),
            ("stats.json", {"total": len(codes), "updated": now,
                            "source": "data/codes-*.json (sync-data/copy)"},
             "total")):
        path = os.path.join(data, fname)
        try:
            with open(path) as f:
                old = json.load(f)
        except Exception:
            old = {}
        if old.get(key) != payload[key]:
            with open(path, "w") as f:
                json.dump(payload, f, separators=(",", ":"))
                f.write("\n")
    return len(codes)



# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P10-merge
def merge(root, exported, limit=LIMIT, token=None, opener=urllib.request.urlopen,
          sleeper=time.sleep):
    """Write new codes into the data folders, rolling over at the limit.
    Returns (added, folders_created, repos_pending)."""
    for code, target in exported.items():
        if not CODE.match(code) or not str(target).startswith("https://"):
            sys.exit(f"bad entry in export: {code!r}")
    current = load_all(root)
    migrate = {}
    for code, target in exported.items():
        if code in current and current[code] != target:
            if _is_url_migration(current[code], target):
                migrate[code] = target
            else:
                sys.exit(f"conflict: {code} already points elsewhere; not writing")
    if migrate:  # rewrite in place, same code, same file, only the URL
        for _, d in data_dirs(root):
            for name in sorted(os.listdir(d)):
                if not re.fullmatch(r"codes-\d{4}\.json", name):
                    continue
                path = os.path.join(d, name)
                with open(path) as f:
                    entries = json.load(f)
                changed = {c: migrate[c] for c in entries if c in migrate}
                if changed:
                    entries.update(changed)
                    with open(path, "w") as f:
                        json.dump(entries, f, sort_keys=True,
                                  separators=(",", ":"))
                        f.write("\n")
        print(f"migrated {len(migrate)} URL(s) d-fly -> github.io "
              f"(codes unchanged)")
    new = {c: u for c, u in exported.items() if c not in current}
    if not new:
        write_index_stats(root)
        return 0, [], []

    dirs = data_dirs(root)
    n, d = dirs[-1] if dirs else (1, os.path.join(root, "data"))
    os.makedirs(d, exist_ok=True)
    size = folder_bytes(d)
    created, pending, chunk = [], [], {}

    def flush():
        if not chunk:
            return
        nums = [int(m.group(1)) for name in os.listdir(d)
                if (m := re.fullmatch(r"codes-(\d{4})\.json", name))]
        path = os.path.join(d, f"codes-{(max(nums) + 1 if nums else 1):04d}.json")
        with open(path, "w") as f:
            json.dump(chunk, f, sort_keys=True, separators=(",", ":"))
            f.write("\n")
        chunk.clear()

    for code, url in sorted(new.items()):
        entry = len(json.dumps({code: url}, separators=(",", ":")).encode())
        if size + entry > limit and size > 0:  # folder full -> next one
            flush()
            n += 1
            d = os.path.join(root, dir_name(n))
            os.makedirs(d, exist_ok=True)
            created.append(d)
            if ensure_github_repo(n, token, opener, sleeper) is None:
                pending.append(repo_name(n))
            size = folder_bytes(d)
        chunk[code] = url
        size += entry
    flush()
    write_index_stats(root)
    return len(new), created, pending


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P11-fetch-export
def fetch_export(url, opener=urllib.request.urlopen):
    """GET <worker>/export. Own User-Agent + Accept: without them the
    worker/Cloudflare answered HTTP 403 to plain urllib (2026-12-21)."""
    req = urllib.request.Request(
        url.rstrip("/") + "/export",
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with opener(req, timeout=30) as r:
        return json.load(r)


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P12-main
def main():
    url = os.environ.get("WORKER_URL", "")
    if not url or "WORKER_URL" in url:
        print("WORKER_URL not set yet; nothing to sync."); return
    exported = fetch_export(url)
    before = len(load_all(ROOT))
    added, created, pending = merge(ROOT, exported, token=os.environ.get("GH_PAT", ""))
    print(f"{before} -> {before + added} codes; new folders: {created or 'none'}")
    for repo in pending:
        print(f"PENDING: create GitHub repository {repo} (no GH_PAT)")


# INDICE-MARCA dragonfly-resolver/program/sync-data.py#P13-main
if __name__ == "__main__":
    main()
