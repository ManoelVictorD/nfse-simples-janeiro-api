# SLO e rollback: NFS-e Simples Janeiro API

## Objetivo de nível de serviço

Disponibilidade da API e da demonstração: 99,5% das verificações do
workflow de uptime em janela móvel de 30 dias, com orçamento de erro
de 0,5%. Correção da regra: 100% das consultas de fronteira
(2026-12-31, 2027-01-01, 2027-02-28 e 2027-03-01) respondendo a
situação da tabela de decisão, conferidas pela suíte a cada subida.
Latência do núcleo: dentro do orçamento de `scripts/perf_budget.py`
em toda execução do CI. Frescor: zero dia exibindo regra vencida como
atual, com validade declarada até 2027-03-31 e gate que reprova
vencido.

## Queima do orçamento de erro

Consumo de metade do orçamento de 0,5% em 7 dias congela mudança que
não seja correção, até a causa ser registrada. Orçamento esgotado em
30 dias exige postmortem sem culpa e revisão do alvo antes de nova
funcionalidade. Erro de regra, mesmo com disponibilidade perfeita,
conta como queima total do mês, porque a confiança é o serviço.

## ROLLBACK

Procedimento de rollback: republicar a árvore do último commit bom
como commit novo na main, sem reescrever histórico, aguardar o CI
verde no HEAD resultante e repetir as consultas de fronteira e o
`/healthz`. O caminho é exercitado por `scripts/drill_rollback.py` e
registrado em `docs/DRILL-ROLLBACK.md`. Rollback de regra fiscal
exige fonte nova registrada em `data/regra.json` no mesmo commit.
