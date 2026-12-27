// INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
// AUX 101 | dragonfly-resolver/sw.js | dgfly | estado: usado
// Resumo: service worker cache
// Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
// INDICE-MARCA dragonfly-resolver/sw.js#P01-arquivo | parte arquivo | linha 0013
//   entrada: pagina dgfly | saida: cache navegador | quem chama: navegador
//   erro que pega: divergencia desta parte contra o esperado do dgfly, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCAS-FIM
// INDICE-MARCA dragonfly-resolver/sw.js#P01-arquivo
const CACHE = 'dragonfly-v1';
const ASSETS = [
  '/',
  '/index.html',
  '/manifest.webmanifest',
  '/icons/icon-48.png',
  '/icons/icon-96.png',
  '/icons/icon-144.png',
  '/icons/icon-192.png',
  '/icons/icon-512.png',
  '/icons/icon-maskable-512.png'
];

self.addEventListener('install', (event) => {
  event.waitUntil(caches.open(CACHE).then((cache) => cache.addAll(ASSETS)));
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE).map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);
  // Never cache registration or resolution: always go to the network.
  if (event.request.method !== 'GET' || url.origin !== self.location.origin ||
      url.pathname.startsWith('/api/') || url.pathname.startsWith('/r/')) {
    return;
  }
  if (event.request.mode === 'navigate') {
    event.respondWith(fetch(event.request).catch(() => caches.match('/index.html')));
    return;
  }
  event.respondWith(
    caches.match(event.request).then((cached) => cached || fetch(event.request))
  );
});
