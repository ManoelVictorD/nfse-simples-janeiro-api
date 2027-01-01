# Plantão do calendário fiscal: operação da API da NFS-e do Simples

O relógio manda neste serviço. Em 01/01/2027 a NFS-e do Simples passa
a informar IBS e CBS, inclusive na emissão automática do feriado, e só
em 01/03/2027 a cobrança começa. Operar aqui é manter esses dois
calendários separados sob qualquer pressão de virada de ano.

## Subida de uma versão nova

Antes do push, rode `ruff check .`, `mypy src`,
`coverage run -m pytest -q`, `python scripts/contrato_dados.py` e
`python scripts/inventario_api.py`. Rota nova só sobe com o inventário
regenerado por `python scripts/inventario_api.py --escrever` no mesmo
commit. Depois da subida, confira `/healthz` com frescor não vencido,
uma consulta de janeiro respondendo informar sem cobrar e o OpenAPI
em `/openapi.json` listando as cinco rotas de negócio.

## Saúde em janeiro e fevereiro

O sinal que importa é a situação certa na data certa: 2027-01-01
informa sem cobrar, 2027-02-28 continua igual, 2027-03-01 informa e
cobra. Confira também `/v1/frescor` dentro da validade de 2027-03-31
e o workflow de uptime da demonstração. Erro 422 em massa quase sempre
é cliente mandando regime ou documento fora do recorte, e a resposta
fixa sem detalhe interno é o comportamento correto, com o detalhe no
log do servidor para diagnóstico.

## Incidente e diagnóstico

Resposta inventada fora do recorte é o incidente grave: pare a
divulgação, capture a consulta exata, rode o teste diferencial de
`tests/test_antecipatorios.py` e só volte com a tabela de decisão
verde. Webhook recusando URL pública: confira esquema https e host
fora de rede interna em `core/webhook.py`, nunca afrouxe a recusa de
localhost e IP privado para destravar cliente. Falha de rede do lado
de quem consome: o cliente em `core/cliente.py` tenta no máximo três
vezes e devolve erro tratado com a CLI local como recuperação.

## Rollback com o calendário andando

Rollback é republicar a árvore do último commit bom como commit novo,
nunca reescrever a main, e repetir as três consultas de fronteira
depois da republicação. O drill em `scripts/drill_rollback.py` prova
o caminho antes de ele ser necessário no feriado. Regra fiscal errada
não se corrige com rollback silencioso: corrige, registra a fonte nova
em `data/regra.json` e avisa quem assinou o webhook de mudança.

## Escalação

Mantenedor: Manoel Victor Duarte, pelo repositório
ManoelVictorD/nfse-simples-janeiro-api. Segurança segue `SECURITY.md`.
Frescor vencido sem reconferência em 24 horas: a API continua no ar
declarando vencido em `/healthz`, e nenhum texto novo afirma
atualidade até a fonte ser reconferida.
