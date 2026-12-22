#!/usr/bin/env python3
"""Sync Dragonfly codes from andradepsa/dragonfly into this repository.

Rules (Paulo's instructions):
- The resolver base (resolver.html, _worker.js, _routes.json) is copied
  once, only if missing. It is never updated by the scheduled sync.
- The continuous sync is only for codes: code maps/registries.
- Only NEW codes are added. Existing codes are never deleted or changed.
  If the source changes an existing code, the local value is kept and
  the conflict is reported in the workflow log.
- Before a code file is updated, its previous version is saved under
  backup/ as a safety copy.
- The source repository is only read, never modified.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/andradepsa/dragonfly/main"
ROOT = Path(__file__).resolve().parent.parent
BACKUP = ROOT / "backup"

# Code maps/registries synced continuously (add-only).
DICT_FILES = [
    "resolver-map.json",   # Dragonfly code -> URL
    "resolve-map.json",    # Dragonfly code -> {code, title, discipline, url}
    "code-registry.json",  # article slug -> code suffix
    "code-legacy.json",    # article slug -> legacy code suffix
]
LIST_FILE = "url-registry.json"  # codes registered through the public API

summary = []


def log(line):
    print(line, flush=True)
    summary.append(line)


def fetch(name):
    req = urllib.request.Request(
        f"{SOURCE}/{name}", headers={"User-Agent": "dragonfly-resolver-sync"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8")


# ---------------------------------------------------------------- base copy
def extract_function(src, name):
    m = re.search(rf"^(?:async function|function) {name}\b", src, re.M)
    if not m:
        raise SystemExit(f"function {name} not found in source _worker.js")
    nxt = re.search(
                r"^(?:async function|function|const [A-Z_]+ =|let _|export default )",
        src[m.end():],
        re.M,
    )
    end = m.end() + nxt.start() if nxt else len(src)
    return src[m.start():end].rstrip() + "\n"


def build_worker(src):
    """Extract only the resolver/API part of the source _worker.js."""
    parts = [
        "// Dragonfly Resolver - resolver/API part copied from "
        "andradepsa/dragonfly (_worker.js).\n"
        "// Papers, disciplines, Central, stats and downloads are not "
        "included.\n"
        "// Code maps live in this repository and are synced add-only "
        "by scripts/sync_resolver_codes.py.\n"
    ]
    for name in [
        "cors", "json", "hash", "clean", "ensureSchema", "_ensureSchema",
        "bareCode", "staticResolveMap", "liveCode", "serveCode",
        "serveResolveApi", "privateHost", "normalizeUrl",
        "decodeEntities", "fetchTitle", "mintSuffix",
        "serveRegisterApi", "serveGenerateApi", "searchLinks",
        "serveSearchApi",
    ]:
        parts.append(extract_function(src, name) + (("let _schemaReady = null;" + chr(10)) if name == "ensureSchema" else ""))
 
    worker = "\n".join(parts)
    # Drop the stats table from ensureSchema; keep only the code registry.
    worker = re.sub(
        r"  await db\.prepare\(`CREATE TABLE IF NOT EXISTS dg_events.*?"
        r"(?=  // URL registry)",
        "",
        worker,
        flags=re.S,
    )
    # Drop the discipline fallback; disciplines are not copied.
    worker = re.sub(
        r"\n  const disc = await disciplineCode\(code\);"
        r"\n  if \(disc\) return Response\.redirect\(disc\.url, 302\);",
        "",
        worker,
    )
    worker = re.sub(
        r"\n  const disc = await disciplineCode\(code\);"
                r"\n  if \(disc\) \{.*?\}\); \}",
        "",
        worker,
        flags=re.S,
    )
    worker += """
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const path = url.pathname;
    if (path === "/api/generate") return serveGenerateApi(request, env);
    if (path === "/api/register" || path.startsWith("/api/register/")) return serveRegisterApi(request, env);
    if (path === "/api/search" || path.startsWith("/api/search/")) return serveSearchApi(request, env);
    if (path.startsWith("/api/resolve/")) return serveResolveApi(request, env);
    if (path === "/r" || path.startsWith("/r/")) return serveCode(request, env);
    if (env.ASSETS) return env.ASSETS.fetch(request);
    return json({ error: "not found" }, 404);
  },
};
"""
    for forbidden in [
        "serveStats", "serveDownload", "servePaper", "disciplineCode",
        "DISCIPLINE_REPOS", "dg_events", "urn-map",
    ]:
        if forbidden in worker:
            raise SystemExit(f"forbidden content in extracted worker: {forbidden}")
    return worker


def copy_base_once():
    if not (ROOT / "resolver.html").exists():
        (ROOT / "resolver.html").write_text(fetch("resolver.html"), encoding="utf-8")
        log("base: copied resolver.html (initial copy)")
    if not (ROOT / "_worker.js").exists():
        (ROOT / "_worker.js").write_text(build_worker(fetch("_worker.js")), encoding="utf-8")
        log("base: copied _worker.js resolver/API part (initial copy)")
    if not (ROOT / "_routes.json").exists():
        routes = {"version": 1, "include": ["/api/*", "/r", "/r/*"], "exclude": []}
        (ROOT / "_routes.json").write_text(json.dumps(routes, indent=2) + "\n", encoding="utf-8")
        log("base: created _routes.json with resolver routes only")


# ---------------------------------------------------------------- code sync
def backup_before_update(name, current_text):
    BACKUP.mkdir(exist_ok=True)
    (BACKUP / name).write_text(current_text, encoding="utf-8")


def append_dict_entries(current_text, new_entries):
    """Append new keys, preserving the existing file text byte for byte."""
    body = current_text.rstrip()
    assert body.endswith("}"), "expected a JSON object"
    body = body[:-1].rstrip()
    lines = [
        "  " + json.dumps(k, ensure_ascii=False) + ": "
        + json.dumps(v, ensure_ascii=False)
        for k, v in new_entries.items()
    ]
    if body.endswith("{"):
        return body + "\n" + ",\n".join(lines) + "\n}\n"
    return body + ",\n" + ",\n".join(lines) + "\n}\n"


def sync_dict_file(name):
    source_text = fetch(name)
    source = json.loads(source_text)
    local_path = ROOT / name
    if not local_path.exists():
        local_path.write_text(source_text, encoding="utf-8")
        backup_before_update(name, source_text)
        log(f"{name}: initial copy, {len(source)} codes; backup saved")
        return len(source)
    current_text = local_path.read_text(encoding="utf-8")
    local = json.loads(current_text)
    new_entries = {k: v for k, v in source.items() if k not in local}
    conflicts = [k for k in source if k in local and local[k] != source[k]]
    if conflicts:
        log(f"{name}: {len(conflicts)} existing codes differ in source; "
            f"keeping local values, e.g. {conflicts[:3]}")
    if not new_entries:
        log(f"{name}: no new codes ({len(local)} codes kept)")
        return 0
    backup_before_update(name, current_text)
    local_path.write_text(append_dict_entries(current_text, new_entries), encoding="utf-8")
    log(f"{name}: added {len(new_entries)} new codes "
        f"({len(local)} -> {len(local) + len(new_entries)}); backup saved")
    return len(new_entries)


def sync_list_file(name):
    source_text = fetch(name)
    source = json.loads(source_text)
    source_codes = source.get("codes", [])
    local_path = ROOT / name
    if not local_path.exists():
        local_path.write_text(source_text, encoding="utf-8")
        backup_before_update(name, source_text)
        log(f"{name}: initial copy, {len(source_codes)} codes; backup saved")
        return len(source_codes)
    current_text = local_path.read_text(encoding="utf-8")
    local = json.loads(current_text)
    local_codes = local.get("codes", [])
    known = {entry.get("code") for entry in local_codes}
    new_entries = [e for e in source_codes if e.get("code") not in known]
    changed = [
        e.get("code") for e in source_codes
        if e.get("code") in known
        and e not in local_codes
    ]
    if changed:
        log(f"{name}: {len(changed)} existing codes differ in source; "
            f"keeping local values, e.g. {changed[:3]}")
    if not new_entries:
        log(f"{name}: no new codes ({len(local_codes)} codes kept)")
        return 0
    backup_before_update(name, current_text)
    local["codes"] = local_codes + new_entries
    local["count"] = len(local["codes"])
    if source.get("exported_at"):
        local["exported_at"] = source["exported_at"]
    local_path.write_text(json.dumps(local, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    log(f"{name}: added {len(new_entries)} new codes "
        f"({len(local_codes)} -> {len(local['codes'])}); backup saved")
    return len(new_entries)


def main():
    copy_base_once()
    added = sum(sync_dict_file(name) for name in DICT_FILES)
    added += sync_list_file(LIST_FILE)
    log(f"total new codes added: {added}")
    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with open(step_summary, "a", encoding="utf-8") as fh:
            fh.write("## Dragonfly code sync\n\n")
            for line in summary:
                fh.write(f"- {line}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
