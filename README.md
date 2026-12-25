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


## Secondary attach test status

Updated 2026-12-23 04:35 America/Sao_Paulo. Secondary test page: https://andradepsa.github.io/dragonfly-resolver/attach.html . It is built from the whole approved page, with only the attach card, scoped CSS and attach script inserted. End to end test run 2: 24 PASS, 2 FAIL. The failures were the missing dark media query in the approved page and the API test base. The API base was fixed and run 3 was requested. Empty attach files are refused. The main page was not changed.

## Correcao 2026-12-23 12:37 (America/Sao_Paulo) — leitura estatica, sem limite de programa

Erro: a API do Worker respondeu 429 / erro 1027 (limite diario gratuito de 100.000 requisicoes da conta Cloudflare inteira; painel mostrava 147.602/100.000 no dia UTC, reset a meia-noite UTC = 21:00 BRT). Parou entre 07:17 e 08:08 de 2026-12-23. Nao era o codigo da pagina.

Correcao gratis e sem apagar codigo nem mudar interface/URL/codigos existentes:
- Total: pagina le `data/stats.json` (arquivo pronto), nao chama `/api/stats`.
- Resolver e gerar para URL ja conhecida: pagina le `data/index.json` + `data/codes-*.json` com cache do navegador (`force-cache`), nao chama o Worker. Mesmo codigo de antes.
- URL nova com Worker fora do ar: codigo deterministico gerado na pagina (SHA-256 da URL, formato `Dragonfly-` + 12), guardado no navegador e enfileirado; quando o Worker voltar, a pagina registra o mesmo codigo (Worker aceita `code` valido enviado). Resolve na hora neste navegador; para outros, apos o registro/sync.
- Worker continua existindo para registro/contagem; leitura nao depende mais dele.

AVISO PARA AS OUTRAS FRENTES (resolver uma por vez; esta foi so o gerador/resolvedor): Central de Estudos e o gerador de papers usam a mesma conta Cloudflare e vao bater no mesmo limite 1027/429. Aplicar o mesmo padrao la: ler arquivo pronto/estatico com cache, sem chamar programa (Worker/Pages Function) a cada leitura. Programa so para escrita rara.

Manutencao: ao criar `data/codes-0015.json` etc., acrescentar o arquivo em `data/index.json`; atualizar `data/stats.json` a partir do total do Worker quando ele estiver no ar (sync de 5 min ja chama o Worker uma vez).

## dgfly 10 consulta + 10 gerar no GitHub, MMC atras do endereco Cloudflare - 2026-12-25 18:32 America/Sao_Paulo

Quem fez: andradepsageral2@gmail.com, ordem de Paulo 2026-12-25 18:32.

- Endereco que a pessoa usa continua um so: https://dgfly.pages.dev/ (so o endereco e da Cloudflare; visual igual, nada mudou na tela).
- Atras dele, 10 paginas GitHub de consulta e 10 de gerar: consulta em https://andradepsa.github.io/dgfly-consulta-01/ ate -10/, gerar em https://andradepsa.github.io/dgfly-consulta-01/gera/ ate -10/gera/. GitHub barrou criar 20 repos de uma vez (too many repositories, too quickly), entao consulta e gera dividem os mesmos 10 sites; sao 20 paginas em 10 sites, cada site com seu limite de trafego do GitHub Pages.
- MMC sem espera: a pagina principal escolhe a pagina menos usada (consulta e gerar separados) e chama direto, sem fila e sem espera.
- Consulta nao chama programa: cada pagina de consulta guarda copia completa dos codigos partida em arquivos pequenos por primeira letra do sufixo; consultar baixa so o arquivinho daquele codigo. Codigos da Central de Estudos e dos papers Dragonfly entram na mesma copia.
- Gerar: pagina de gerar guarda copia por URL partida por hash; URL conhecida devolve o mesmo codigo sem chamar programa. URL nova grava de verdade pelo Worker existente (1 chamada so para URL nova, para gravar; pagina estatica sozinha nao grava). Mesma URL, mesmo codigo; codigo existente nao muda.
- Se a copia escolhida atrasar, a pagina principal cai para a leitura central data/ do repo dragonfly-resolver, e depois para o Worker. Nada quebra se uma copia atrasar.
- Atualizacao das copias: program/sync-10mais10.py no repo andradepsa/dragonfly-resolver, workflow sync-10mais10.yml de hora em hora e manual; le data/codes-*.json e copia para os 10 sites.
- Prova 2026-12-25: preview antes de producao em https://andradepsa.github.io/dgfly-consulta-01/preview-10mais10.html; MMC 20 escolhas dividiu 2 em cada pagina; codigo de paper Dragonfly-2UXJwQrl2jSw e codigo Central Dragonfly-E2dO6K51YKCM resolvidos nas paginas de consulta; URL conhecida devolveu o mesmo codigo na pagina de gerar; as 20 paginas responderam 200; URL nova de teste gravou codigo Dragonfly-cv5MvSHpV5nB, mesma URL devolveu o mesmo codigo, resolveu, e depois da sincronizacao o codigo novo apareceu nas 10 paginas de consulta (total 30.487 codigos). Pagina principal no ar com MMC em dgfly.pages.dev e no GitHub Pages do resolver, commit e5e1dfb. Sem login Cloudflare: a subida no repo publicou sozinha no endereco dgfly.
- Nao mexido: home fly, PORTO SEGURO, padrao do paper, codigos existentes.
