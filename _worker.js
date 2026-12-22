// Dragonfly Resolver - resolver/API part copied from andradepsa/dragonfly (_worker.js).
// Papers, disciplines, Central, stats and downloads are not included.
// Code maps live in this repository and are synced add-only by scripts/sync_resolver_codes.py.

function cors() {
  return {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
  };
}

function json(data, status = 200) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors() },
  });
}

async function hash(text) {
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("").slice(0, 24);
}

function clean(v, max = 80) {
  return String(v ?? "").replace(/[\u0000-\u001f<>]/g, "").slice(0, max);
}

async function ensureSchema(db) {
  if (!_schemaReady) _schemaReady = _ensureSchema(db).catch((e) => { _schemaReady = null; throw e; });
  return _schemaReady;
}
let _schemaReady = null;

async function _ensureSchema(db) {
  // URL registry (Paulo 2026-12-21): code <-> one exact public https URL,
  // like DOI: register the URL, receive the code; resolve the code, get
  // the URL back. Live registry in D1 (no secret in the browser); the
  // public export endpoint feeds the GitHub backup (program/export_codes.py).
  await db.prepare(`CREATE TABLE IF NOT EXISTS dg_codes (
    code TEXT PRIMARY KEY, url TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL DEFAULT '', created_at INTEGER NOT NULL)`).run();
  await db.prepare(`CREATE TABLE IF NOT EXISTS dg_code_rate (
    visitor TEXT NOT NULL, day TEXT NOT NULL, n INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (visitor, day))`).run();
}

function bareCode(v) {
  // Fixed part "Dragonfly-" + 12 changing chars; bare 12 and legacy 10 accepted.
  return String(v || "").replace(/^dragonfly-/i, "");
}

async function staticResolveMap(request, env) {
  try {
    const m = await env.ASSETS.fetch(new URL("/resolve-map.json", request.url));
    if (m.ok) { const base = await m.json(); try { const r = await env.ASSETS.fetch(new URL("/resolver-map.json", request.url)); if (r.ok) { const extra = await r.json(); for (const [k, v] of Object.entries(extra)) if (!base[k]) base[k] = { code: k, title: v, discipline: "auditoria", url: v }; } } catch {} return base; }
  } catch { /* fall through to the live registry */ }
  return null;
}

async function liveCode(env, code) {
  // Registered URL for a 12-char code, or null. Never throws into resolving.
  if (!env.DB || !/^[A-Za-z0-9]{12}$/.test(code)) return null;
  try {
    await ensureSchema(env.DB);
    return await env.DB.prepare(
      "SELECT code,url,title FROM dg_codes WHERE code=?").bind(code).first();
  } catch { return null; }
}

async function serveCode(request, env) {
  // Own resolver (Paulo 2026-12-21): /r/Dragonfly-<12> or /r/<12> -> article; legacy <10> too.
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const code = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(3)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{10}([A-Za-z0-9]{2})?$/.test(code)) return json({ error: "invalid code" }, 400);
  const mapRes = await env.ASSETS.fetch(new URL("/resolver-map.json", request.url));
  if (mapRes.ok) {
    const target = (await mapRes.json())[code];
    if (target) return Response.redirect(target, 302);
  }
  const live = await liveCode(env, code);
  if (live) return Response.redirect(live.url, 302);
  return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
}

async function serveResolveApi(request, env) {
  // Public read-only API (Paulo 2026-12-21): free, no sign-up, resolution only.
  // GET /api/resolve/Dragonfly-<12> (or bare <12>, legacy <10>) -> JSON code/title/
  // discipline/url; unknown -> 404 JSON. No posting, no registration.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const code = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(13)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{10}([A-Za-z0-9]{2})?$/.test(code)) return json({ error: "invalid code" }, 400);
  const map = await staticResolveMap(request, env);
  const hit = map && map[code];
  if (hit) {
    const canonical = hit.code || code;
    return json({ code: "Dragonfly-" + canonical, title: hit.title,
      discipline: hit.discipline, url: hit.url,
      resolver: "https://d-fly.pages.dev/r/Dragonfly-" + canonical });
  }
  const live = await liveCode(env, code);
  if (live) return json({ code: "Dragonfly-" + live.code,
    title: live.title || null, discipline: "Registered URL", url: live.url,
    resolver: "https://d-fly.pages.dev/r/Dragonfly-" + live.code });
  return json({ error: "code not found", code: "Dragonfly-" + code }, 404);
}

function privateHost(host) {
  // SSRF guard: only public https hosts may be registered or fetched.
  const h = String(host || "").toLowerCase().replace(/\.$/, "");
  if (!h || h === "localhost" || /\.(local|internal|home|lan|invalid|test|example)$/.test(h)
      || !h.includes(".")) return true;
  const v4 = h.match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/);
  if (v4) {
    const [a, b] = [+v4[1], +v4[2]];
    return a === 0 || a === 10 || a === 127 || a >= 224
      || (a === 100 && b >= 64 && b <= 127) || (a === 169 && b === 254)
      || (a === 172 && b >= 16 && b <= 31) || (a === 192 && (b === 0 || b === 88 || b === 168))
      || (a === 198 && (b === 18 || b === 19 || b === 51))
      || (a === 203 && b === 0) || v4.slice(1).some((x) => +x > 255);
  }
  if (h.includes(":")) {  // IPv6 literal: only global unicast 2000::/3 passes
    const first = h.replace(/^\[|\]$/g, "").split(":")[0];
    const n = first === "" ? 0 : parseInt(first, 16);
    return !(n >= 0x2000 && n <= 0x3fff);
  }
  return false;
}

function normalizeUrl(raw) {
  // One exact URL, one code (Paulo 2026-12-21): keep path and query exactly
  // as given (a different query is a different page/video); only safe
  // normalization: https only, lower-case host, default port and fragment
  // dropped. Credentials in the URL are refused, never stored.
  let u;
  try { u = new URL(String(raw || "").trim()); } catch { return null; }
  if (u.protocol !== "https:" || u.username || u.password) return null;
  if (u.port && u.port !== "443") return null;
  if (privateHost(u.hostname)) return null;
  if (u.hostname === "d-fly.pages.dev" && /^\/(r|api|urn)(\/|$)/.test(u.pathname))
    return null;  // no resolver loops
  u.hash = ""; u.port = "";
  return u.toString();
}

function decodeEntities(t) {
  return t.replace(/&(#x?[0-9a-fA-F]+|[a-zA-Z]+);/g, (m, e) => {
    if (e[0] === "#") {
      const n = e[1] === "x" || e[1] === "X" ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      return Number.isFinite(n) && n > 0 && n < 0x110000 ? String.fromCodePoint(n) : m;
    }
    return { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " " }[e] || m;
  });
}

async function fetchTitle(url) {
  // Complementary data from the original page (Paulo 2026-12-21): its title.
  // Best-effort only: any failure registers the URL without a title, never
  // an invented one. Manual redirects re-validated hop by hop, 5 s timeout,
  // 256 KB cap, HTML only.
  let current = url;
  for (let hop = 0; hop <= 3; hop++) {
    const ctl = new AbortController();
    const timer = setTimeout(() => ctl.abort(), 5000);
    let res;
    try {
      res = await fetch(current, { redirect: "manual", signal: ctl.signal,
        headers: { "user-agent": "Dragonfly resolver title check (+https://d-fly.pages.dev/resolver)",
          accept: "text/html,application/xhtml+xml" } });
    } catch { clearTimeout(timer); return ""; }
    clearTimeout(timer);
    if (res.status >= 300 && res.status < 400) {
      const loc = res.headers.get("location");
      if (!loc || hop === 3) return "";
      let next;
      try { next = new URL(loc, current).toString(); } catch { return ""; }
      current = normalizeUrl(next);
      if (!current) return "";
      continue;
    }
    if (!res.ok || !/text\/html|application\/xhtml/i.test(res.headers.get("content-type") || ""))
      return "";
    let text = "";
    try {
      const reader = res.body.getReader(); const dec = new TextDecoder();
      while (text.length < 262144) {
        const { done, value } = await reader.read();
        if (done) break;
        text += dec.decode(value, { stream: true });
        if (/<\/head>/i.test(text)) break;
      }
      try { await reader.cancel(); } catch { /* done reading */ }
    } catch { return ""; }
    const pick = (re) => { const m = text.match(re); return m ? m[1] : ""; };
    const raw = pick(/<meta[^>]+property=["']og:title["'][^>]+content=["']([^"']+)["']/i)
      || pick(/<meta[^>]+content=["']([^"']+)["'][^>]+property=["']og:title["']/i)
      || pick(/<meta[^>]+name=["']twitter:title["'][^>]+content=["']([^"']+)["']/i)
      || pick(/<title[^>]*>([\s\S]*?)<\/title>/i);
    return clean(decodeEntities(raw).replace(/\s+/g, " ").trim(), 300);
  }
  return "";
}

function mintSuffix() {
  const A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789";
  let suffix = ""; const b = new Uint8Array(24);
  while (suffix.length < 12) {
    crypto.getRandomValues(b);
    for (const x of b) if (x < 248 && suffix.length < 12) suffix += A[x % 62];
  }
  return suffix;
}

async function serveRegisterApi(request, env) {
  // Register a URL, receive its Dragonfly-<12> code (Paulo 2026-12-21, the
  // DOI model): POST /api/register {"url":"https://..."} -> code bound to
  // that exact URL; the same URL again returns the same code. No sign-up,
  // no personal data, no paper posting. GET /api/register/export is the
  // public registry export that feeds the GitHub backup.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  const pathname = new URL(request.url).pathname;
  if (!env.DB) return json({ error: "registry database not bound yet (bind D1 as DB in Pages settings)" }, 503);
  await ensureSchema(env.DB);
  if (pathname === "/api/register/export") {
    if (request.method !== "GET" && request.method !== "HEAD")
      return json({ error: "method not allowed" }, 405);
    const rows = (await env.DB.prepare(
      "SELECT code,url,title,created_at FROM dg_codes ORDER BY created_at,code LIMIT 10000").all()).results;
    return json({ count: rows.length, codes: rows.map((r) => ({
      code: "Dragonfly-" + r.code, url: r.url, title: r.title || null,
      created_at: new Date(r.created_at).toISOString() })) });
  }
  if (request.method !== "POST") return json({ error: "method not allowed" }, 405);
  let data;
  try { data = await request.json(); } catch { return json({ error: "invalid JSON" }, 400); }
  if (data.website) return json({ error: "invalid registration" }, 400);  // honeypot
  const url = normalizeUrl(data.url);
  if (!url) return json({ error: "only a public https URL without credentials can be registered" }, 400);
  const reply = (row, existing, status) => json({ code: "Dragonfly-" + row.code,
    url: row.url, title: row.title || null, existing,
    resolver: "https://d-fly.pages.dev/r/Dragonfly-" + row.code }, status);
  // A Dragonfly article URL already has its code: return that one.
  const map = await staticResolveMap(request, env);
  if (map) for (const hit of Object.values(map))
    if (hit.url === url) return reply({ code: hit.code, url, title: hit.title }, true, 200);
  const found = await env.DB.prepare(
    "SELECT code,url,title FROM dg_codes WHERE url=?").bind(url).first();
  if (found) return reply(found, true, 200);
  // Anti-spam without accounts: max 20 new registrations/day per visitor
  // (daily-rotating hash, raw IP never stored) and 500/day in total.
  const ua = request.headers.get("user-agent") || "";
  const day = new Date().toISOString().slice(0, 10);
  const visitor = await hash(`${day}|${env.STATS_SALT || "dragonfly"}|${request.headers.get("cf-connecting-ip") || ""}|${ua}`);
  await env.DB.prepare(`INSERT INTO dg_code_rate (visitor,day,n) VALUES (?,?,1)
    ON CONFLICT(visitor,day) DO UPDATE SET n=n+1`).bind(visitor, day).run();
  const mine = await env.DB.prepare(
    "SELECT n FROM dg_code_rate WHERE visitor=? AND day=?").bind(visitor, day).first();
  const total = await env.DB.prepare(
    "SELECT COALESCE(SUM(n),0) AS n FROM dg_code_rate WHERE day=?").bind(day).first();
  if ((mine && mine.n > 20) || (total && total.n > 500))
    return json({ error: "daily registration limit reached, try again tomorrow" }, 429);
  const title = await fetchTitle(url);
  for (let attempt = 0; attempt < 8; attempt++) {
    const code = mintSuffix();
    if (map && map[code]) continue;
    try {
      await env.DB.prepare(
        "INSERT INTO dg_codes (code,url,title,created_at) VALUES (?,?,?,?)")
        .bind(code, url, title, Date.now()).run();
      return reply({ code, url, title }, false, 201);
    } catch {
      const raced = await env.DB.prepare(
        "SELECT code,url,title FROM dg_codes WHERE url=?").bind(url).first();
      if (raced) return reply(raced, true, 200);
      // otherwise the code collided: mint another, without replacement
    }
  }
  return json({ error: "could not mint a free code, try again" }, 503);
}

async function serveGenerateApi(request, env) {
  // Loose codes ended (Paulo 2026-12-21): a code is now generated by
  // registering the URL it points to, exactly like DOI.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  return json({ error: "register a URL to receive its code",
    register: "POST https://d-fly.pages.dev/api/register",
    example: { url: "https://example.org/paper" } }, 400);
}

function searchLinks(code) {
  const q = encodeURIComponent('"' + code + '"');
  return {
    google: "https://www.google.com/search?q=" + q,
    bing: "https://www.bing.com/search?q=" + q,
    duckduckgo: "https://duckduckgo.com/?q=" + q,
  };
}

async function serveSearchApi(request, env) {
  // Public read-only API (Paulo 2026-12-21): GET /api/search/Dragonfly-<12>
  // (or bare <12>) -> JSON with exact web searches (quoted) to find where a
  // code was placed on an external page or comment, plus whether it is
  // registered here. No sign-up, nothing stored, no personal data. Web
  // search depends on indexing: not instant, never private/hidden places.
  if (request.method === "OPTIONS") return new Response(null, { headers: cors() });
  if (request.method !== "GET" && request.method !== "HEAD")
    return json({ error: "method not allowed" }, 405);
  const suffix = bareCode(decodeURIComponent(new URL(request.url).pathname.slice(12)).replace(/^\/+|\/+$/g, ""));
  if (!/^[A-Za-z0-9]{12}$/.test(suffix)) return json({ error: "invalid code" }, 400);
  const code = "Dragonfly-" + suffix;
  let registered = false, article = null;
  const map = await staticResolveMap(request, env);
  const hit = map && map[suffix];
  if (hit) { registered = true;
    article = { title: hit.title, discipline: hit.discipline, url: hit.url }; }
  if (!registered) {
    const live = await liveCode(env, suffix);
    if (live) { registered = true;
      article = { title: live.title || null, discipline: "Registered URL", url: live.url }; }
  }
  return json({ code, registered, article,
    resolver: "https://d-fly.pages.dev/r/" + code,
    search: searchLinks(code),
    note: "Exact web search for this code. It only finds the code after a search engine indexes that page: not instant, and it cannot find a code in a private, hidden or login-only place." });
}
// --- Single paper page (Paulo 2026-12-21): one template for every paper.
// Publishing uploads only the JSON (data/<slug>.json); on display this
// Worker loads that JSON and mounts the page server-side, injecting meta
// (citation_*/DC/OG/JSON-LD) and full content into the first HTML so SEO
// and Google Scholar see a complete page. Canonical:
// https://d-fly.pages.dev/articles/<slug>/ ; PDF/LaTeX keep discipline URLs.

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
