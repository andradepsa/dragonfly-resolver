# Dragonfly Resolver — teste local (nada no ar)

Sisteminha de registro de identificação + recuperação (recuperador),
testado localmente antes de qualquer publicação. Ordem de Paulo,
2026-12-21 21:51: testar a estrutura antes de colocar qualquer coisa
no ar; provar cadastro e criação automática de outra pasta ao bater o
limite de espaço (1 GB no GitHub).

## Arquivos
- `resolver.py` — registro + recuperação + pastas automáticas + servidor
  local (rotas iguais às do vivo: `POST /api/register`,
  `GET /api/resolve/<code>`, `GET /r/<code>`, `GET /api/stats`).
  Só biblioteca padrão do Python.
- `index.html` — página do site profissional aprovada (inglês,
  azul-marinho/azul/verde-água), ligada à API local.
- `test_resolver.py` — 10 provas automáticas.
- `demo/` — demonstração persistente com limite pequeno (500 bytes).

## Regras reaproveitadas do `_worker.js` vivo
Só URL https pública, sem credenciais, sem loop do resolvedor; mesma
URL exata = mesmo código; alfabeto 62, 12 caracteres, aleatoriedade
segura. Emissão padrão continua `Dragonfly-<12>` — nenhum código
existente é trocado. Os 16 formatos aprovados
(DRA/GON/FLY/DRAGONFLY × `- _ . ~` + 12) registram e recuperam quando
pedidos.

## Pasta automática ao bater o limite
Cada pasta `data/shard-0001/`, `shard-0002/`, ... simula um
projeto/repo. Limite configurável (padrão 900 MB, margem antes de
1 GB). Se gravar o próximo código passaria do limite, o programa cria
a próxima pasta sozinho, registra no `manifest.json` (troca atômica) e
continua registrando; a recuperação procura em todas as pastas.

Prova local (limite simulado de 500 bytes, 30 códigos):
4 pastas criadas sozinhas (458/464/466/350 bytes), 30/30 códigos
recuperados dos dois lados, zero perdido, zero duplicado, reinício
mantém tudo, mesma URL continua o mesmo código.

## Limite honesto — o que NÃO está provado
Criar **repo real** no GitHub ao bater 1 GB exige token com permissão
de criar repositório na conta `andradepsa`. Isso não foi executado:
nenhum repo de teste foi criado. `create_github_repo()` em
`resolver.py` é o gancho (POST /user/repos), provado só com mock;
sem token, ele recusa com erro claro. Falta, para produção: token
autorizado + prova real criando `dragonfly-resolver-0002` (ou nome
que Paulo aprovar) + sincronização dos códigos para o repo novo +
resolvedor lendo todos os repos.

## Rodar
```
python3 test_resolver.py          # 10 provas
python3 resolver.py demo 8765     # http://127.0.0.1:8765/ (só local)
```

## Não publicado
Nada foi subido, ativado ou publicado. O repo
`andradepsa/dragonfly-resolver` não foi alterado neste teste; GitHub
Pages continua desligado. Próximo passo depende de ordem de Paulo.

## Correções da auditoria — 2026-12-21 21:55
Falhas 1–10 corrigidas localmente (trava thread+arquivo, escrita atômica
com temporário único, import validado com conflito acusado, XSS fora,
IP disfarçado recusado, corrompido/duplicado acusado, pasta órfã
adotada, limite medido no byte gravado, numeração maior+1, teto de URL
2.048 + limite diário no servidor, IDNA/%41/IPv6 público, porta inválida
com erro limpo, formato divergente avisado, arquivos menores de até
25 MB dentro do shard + índice com cache). Provas:
`python3 test_resolver.py` (10/10) e `python3 test_adversarial.py`
(10/10). Backup da demo antes: `demo-backup-antes-correcao-20261221-2155/`.
Nada publicado. Sistemas online de verificação não receberam o código
(sem autorização de envio); equivalentes locais rodados e lista dos
online no relatório da correção.
