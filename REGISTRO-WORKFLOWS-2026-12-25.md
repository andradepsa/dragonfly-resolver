# Registro workflows velhos e sync-data

Data: 2026-12-25 17:33 America/Sao_Paulo
Assinatura: andradepsageral2@gmail.com

## Desativados (arquivo mantido, disable basta)
Comando: `gh workflow disable <id> --repo andradepsa/dragonfly-resolver`, um por vez.
Estado provado via API e `gh workflow list --all`: `disabled_manually`.

- local-mmc-test.yml (464999671) disabled_manually
- restore-approved-page.yml (465025078) disabled_manually
- test-secondary.yml (465040619) disabled_manually
- test-rollover.yml (463251960) disabled_manually
- register-format-codes.yml (464963053) disabled_manually

Ativos mantidos: copy-dragonfly-codes, Sync data (463251959), pages-build-deployment.

## sync-data dispatch repetido (investigacao, sem desativar)
- Ultimas 100 runs (2026-12-25T18:32:11Z a 20:32:46Z): 100 workflow_dispatch, 0 schedule; actor e triggering_actor: andradepsa em 100/100.
- Ainda disparando na conferencia: run 51844157379 em 2026-12-25T20:33:14Z, workflow_dispatch, actor andradepsa.
- Schedule */5 existe no sync-data.yml, mas total schedule = 15; ultima 2026-12-25T17:25:37Z (run 51821631630).
- Fonte no repo: busca de codigo sem "dispatches", sem "actions/workflows", sem "gh workflow run"; program/worker.js e program/sync-data.py sem dispatch. Nenhum workflow do repo dispara outro.
- Conclusao provada: disparo externo ao repo, com credencial da conta andradepsa (API/gh/UI). Quem exatamente (IA/programa) nao e identificavel pela API do GitHub; nao inventar. Sync vigente nao foi desativado nem alterado.
- Mapas de codigo, attach e pagina principal nao foram tocados.
