// INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
// AUX 22 | dragonfly-resolver/program/test_worker.mjs | teste dgfly | estado: teste
// Resumo: teste Worker com KV falso
// Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P01-kv | parte kv | linha 0039
//   entrada: codigo falso | saida: passa ou falha | quem chama: manual
//   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P02-fresh | parte fresh | linha 0045
//   entrada: codigo falso | saida: passa ou falha | quem chama: manual
//   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P03-call | parte call | linha 0047
//   entrada: codigo falso | saida: passa ou falha | quem chama: manual
//   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P04-ok | parte ok | linha 0051
//   entrada: codigo falso | saida: passa ou falha | quem chama: manual
//   erro que pega: divergencia desta parte contra o esperado do teste dgfly, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCAS-FIM
// Local test: fake KV + fake data/ folder (raw GitHub). Run: node program/test_worker.mjs
let dataFiles = {}; // "codes-0001.json" -> {code:url}
globalThis.fetch = async (u) => {
  const name = String(u).split("/").pop();
  return dataFiles[name]
    ? new Response(JSON.stringify(dataFiles[name]), { status: 200 })
    : new Response("not found", { status: 404 });
};
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P01-kv
const kv = () => { const m = new Map(); return { m,
  get: async k => m.get(k) ?? null,
  put: async (k, v) => m.set(k, v),
  list: async ({ prefix }) => ({ keys: [...m.keys()].filter(k => k.startsWith(prefix)).map(name => ({ name })), list_complete: true }) }; };
let n = 0;
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P02-fresh
const fresh = async () => (await import(`./worker.js?t=${++n}`)).default;
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P03-call
const call = (w, env, method, path, body) => w.fetch(new Request("https://worker.test" + path,
  { method, headers: { "Content-Type": "application/json" }, body: body && JSON.stringify(body) }), env);
let pass = 0, fail = 0;
// INDICE-MARCA dragonfly-resolver/program/test_worker.mjs#P04-ok
const ok = (name, cond) => { cond ? pass++ : fail++; console.log((cond ? "PASS " : "FAIL ") + name); };

// 1. Register mints a random code; export (the future data file) has only code+URL
let w = await fresh(), env = { CODES: kv() }; dataFiles = {};
let r = await call(w, env, "POST", "/api/register", { url: "https://www.matematico10.com.br/" });
let d = await r.json();
ok("register 201 + Dragonfly-<12>", r.status === 201 && /^Dragonfly-[A-Za-z0-9]{12}$/.test(d.code));
const code1 = d.code;
r = await call(w, env, "GET", "/export"); d = await r.json();
ok("export = only {code:url}", JSON.stringify(d) === JSON.stringify({ [code1]: "https://www.matematico10.com.br/" }));

// 2. Same URL = same code
r = await call(w, env, "POST", "/api/register", { url: "https://www.matematico10.com.br/" }); d = await r.json();
ok("same URL, same code", d.code === code1 && d.existing === true);

// 3. Resolve before sync falls back to KV; /r redirects
r = await call(w, env, "GET", "/api/resolve/" + code1); d = await r.json();
ok("resolve pre-sync via KV", d.url === "https://www.matematico10.com.br/");
r = await call(w, env, "GET", "/r/" + code1);
ok("/r redirects 302", r.status === 302 && r.headers.get("location") === "https://www.matematico10.com.br/");

// 4. After sync, resolution pulls from the data/ folder (KV empty proves it)
w = await fresh(); env = { CODES: kv() };
dataFiles = { "codes-0001.json": { [code1]: "https://www.matematico10.com.br/" },
              "codes-0002.json": { "Dragonfly-AAAAAAAAAAAA": "https://example.org/page" } };
r = await call(w, env, "GET", "/api/resolve/" + code1); d = await r.json();
ok("resolve pulls from data/codes-0001.json", d.url === "https://www.matematico10.com.br/");
r = await call(w, env, "GET", "/api/resolve/Dragonfly-AAAAAAAAAAAA"); d = await r.json();
ok("resolve pulls from data/codes-0002.json too", d.url === "https://example.org/page");
r = await call(w, env, "POST", "/api/register", { url: "https://example.org/page" }); d = await r.json();
ok("URL already in data/ returns its code", d.code === "Dragonfly-AAAAAAAAAAAA" && d.existing === true);

// 5. Unknown code / invalid URL
r = await call(w, env, "GET", "/api/resolve/Dragonfly-ZZZZZZZZZZZZ");
ok("unknown code 404", r.status === 404);
for (const bad of ["http://example.org/", "not a url", "https://user:pw@example.org/", "javascript:alert(1)"]) {
  r = await call(w, env, "POST", "/api/register", { url: bad });
  ok("invalid URL refused: " + bad, r.status === 400);
}

// 6. Collision mints another code (stub randomness: AAAA... taken, then BBBB...)
w = await fresh(); env = { CODES: kv() }; dataFiles = {};
await env.CODES.put("c:Dragonfly-AAAAAAAAAAAA", "https://taken.example.org/");
const real = crypto.getRandomValues.bind(crypto); let calls = 0;
crypto.getRandomValues = (a) => { a.fill(calls++ === 0 ? 0 : 1); return a; };
r = await call(w, env, "POST", "/api/register", { url: "https://new.example.org/" }); d = await r.json();
crypto.getRandomValues = real;
ok("collision -> another code", d.code === "Dragonfly-BBBBBBBBBBBB");

// 7. Counts: each open +1 per code and total; stats reads; 404 does not count; export unchanged
w = await fresh(); env = { CODES: kv() }; dataFiles = {};
r = await call(w, env, "POST", "/api/register", { url: "https://count.example.org/" }); d = await r.json();
const cc = d.code;
r = await call(w, env, "GET", "/api/resolve/" + cc); d = await r.json();
ok("first open = 1", d.opens === 1);
r = await call(w, env, "GET", "/r/" + cc);
ok("/r still redirects", r.status === 302);
r = await call(w, env, "GET", "/api/stats/" + cc); d = await r.json();
ok("code opens = 2 after resolve + /r", d.opens === 2);
r = await call(w, env, "GET", "/api/resolve/Dragonfly-ZZZZZZZZZZZZ");
r = await call(w, env, "GET", "/api/stats"); d = await r.json();
ok("total = 2 (404 not counted)", d.total === 2);
r = await call(w, env, "GET", "/export"); d = await r.json();
ok("export still only code+URL (no counts in data)", JSON.stringify(d) === JSON.stringify({ [cc]: "https://count.example.org/" }));
r = await call(w, env, "POST", "/api/register", { url: "https://count.example.org/" }); d = await r.json();
ok("same URL same code after counts", d.code === cc && d.existing === true);

// 8. No personal data in KV: only c:/u:/r:/n: keys
const keys = [...env.CODES.m.keys()];
ok("KV keys only c:/u:/r:/n:", keys.every(k => /^[curn]:/.test(k)));

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
