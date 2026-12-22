# Dragonfly Resolver Project

This is the project for the Dragonfly Resolver app for the Microsoft Store.
It contains a copy of the Dragonfly resolver from
[andradepsa/dragonfly](https://github.com/andradepsa/dragonfly), plus the
code maps/registries, kept in sync automatically (see below).

## What it does

The app has one purpose:

- Register a URL and get its Dragonfly code; or
- Look up a Dragonfly code and get the URL.

## API

It uses the public API at https://d-fly.pages.dev/resolver, with no sign-in required:

- `POST /api/register` — register a URL and get a Dragonfly code
- `GET /api/resolve/Dragonfly-<12>` — look up a code and get the URL
- `/r/<code>` — open the URL for a code

The copied worker also keeps the resolver's `GET /api/generate` and
`GET /api/search` endpoints.

## What was copied

Resolver base (initial copy, not continuously updated):

- `resolver.html` — the resolver page
- `_worker.js` — only the resolver/API part of the original worker
  (papers, disciplines, Central, stats and downloads are not included)
- `_routes.json` — only the `/api/*`, `/r` and `/r/*` routes

Code maps/registries (synced continuously, add-only):

- `resolver-map.json` — Dragonfly code -> URL
- `resolve-map.json` — Dragonfly code -> code, title, discipline, URL
- `url-registry.json` — codes registered through the public API
- `code-registry.json` — article slug -> code suffix
- `code-legacy.json` — article slug -> legacy code suffix
- `backup/` — safety copy of each code file before its last update

Not copied: papers, disciplines, Central, statistics, downloads,
`urn-map.json`, `identifier-registry.json`, and the rest of the original
site. The original repository is never modified by the sync.

## Code sync

`.github/workflows/sync-codes.yml` runs every 30 minutes (and on manual
dispatch) and runs `scripts/sync_resolver_codes.py`. The continuous sync
is only for codes:

- A new code that enters the original resolver is added here.
- Existing codes are never deleted or changed. If the source changes an
  existing code, the local value is kept and the conflict is reported in
  the workflow log.
- Before a code file is updated, its previous version is saved in
  `backup/`.
- If there are no new codes, nothing is committed.

## Status

Resolver base and code maps copied; automatic code sync active.
The Microsoft Store app itself has not been created yet.
