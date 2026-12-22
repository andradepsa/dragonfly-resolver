# Dragonfly Resolver

Register a URL. Get a code. Search the code. Open the URL.

## How it works

1. Register a URL.
2. Get a code for that URL.
3. Search the code.
4. Open the URL.

Only two pieces of information are stored: the code and the URL. Nothing else.

## Code formats

There are 16 formats: 4 prefixes (DRA, GON, FLY, DRAGONFLY) × 4 separators (-, _, ., ~). Each code has 12 characters after the separator, with 62 possibilities per position — 51.6 sextillion codes in total.

| Prefix | `-` | `_` | `.` | `~` |
| --- | --- | --- | --- | --- |
| DRA | `DRA-<12>` | `DRA_<12>` | `DRA.<12>` | `DRA~<12>` |
| GON | `GON-<12>` | `GON_<12>` | `GON.<12>` | `GON~<12>` |
| FLY | `FLY-<12>` | `FLY_<12>` | `FLY.<12>` | `FLY~<12>` |
| DRAGONFLY | `DRAGONFLY-<12>` | `DRAGONFLY_<12>` | `DRAGONFLY.<12>` | `DRAGONFLY~<12>` |

The current pattern is `Dragonfly-<12>`. Existing codes never change.

## Structure

- `index.html` — the site page, at the repository root.
- `program/` — the program.
- `data/` — codes and URLs only. A new one is created automatically when the limit is reached.

## API

No login required. The same URL always gets the same code.

- `POST /api/register` — register a URL and get its code.
- `GET /api/resolve/Dragonfly-<12>` — search a code and get its URL.
- `/r/Dragonfly-<12>` — open the URL for a code.
