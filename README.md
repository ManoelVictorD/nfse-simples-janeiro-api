# NFS-e Simples Janeiro API

API livre de obrigação da NFS-e do Simples Nacional em janeiro de 2027: regime, documento, serviço e data entram, sai se precisa informar IBS e CBS, se já há cobrança, a norma, a fonte é o alerta de calendário, separando obrigação acessória de cobrança. CBS adiada para março de 2027 pelo STF, NFS-e do Simples informando IBS e CBS desde 01/01/2027 pelo Ato Conjunto RFB/CGIBS nº 7/2026.

**Demonstração:** https://manoelvictord.github.io/nfse-simples-janeiro-api/

![Demonstração do NFS-e Simples Janeiro API](demo/screenshots/ficha-desktop.jpg)

## A dor

A cobrança da CBS foi para março, mas o campo IBS/CBS na NFS-e do Simples vence em 1º de janeiro, feriado, com emissão automática rodando sozinha.

O STF homologou em 21/12/2026 o adiamento da cobrança de CBS, IBS e Imposto Seletivo para 01/03/2027, mas a NFS-e da maior parte dos serviços do Simples Nacional passa a informar IBS e CBS em 01/01/2027 pelo Ato Conjunto RFB/CGIBS nº 7, de 11/11/2026, inclusive em emissão automática nos feriados de 1º e 2 de janeiro (STF via análises de 21 e 22/12/2026; Conta Azul, atualizado em 22/12/2026).

## Usar a API

```bash
pip install -e .
uvicorn nfse_simples_janeiro_api.app:app --host 127.0.0.1 --port 8000
curl "http://127.0.0.1:8000/v1/obrigação?regime=simples&documento=nfse&data_emissao=2027-01-01"
nfse-simples-janeiro-api consultar --data 2027-01-01
nfse-simples-janeiro-api calendário
```

Rotas: `GET /healthz`, `GET` e `POST /v1/obrigação`, `GET /v1/calendário`, `GET /v1/frescor`, `POST /v1/webhook/assinar`. Webhook nunca é chamado por este processo e URL interna é recusada, sem SSRF.


## Fontes e validade

Recorte conferido em 31/12/2026, válido até 31/03/2027, com teste de frescor que reprova vencido. Fora do recorte, a resposta é conferir, nunca inventar. Ferramenta educativa, sem vínculo com órgão público ou empresa citada.

## Desenvolvimento

```bash
pip install -r requirements-dev.txt && pip install -e .
ruff check . && ruff format --check src tests scripts fuzz
mypy src
coverage run -m pytest -q && coverage report
python scripts/mutation_check.py
python fuzz/fuzz_target.py
python scripts/perf_budget.py
python scripts/frescor_check.py
python scripts/contrato_dados.py
```

## Segurança

- Entrada validada, erro legível, nenhum segredo em código ou log.
- **Canary token (A49) plantado em 31/12/2026:** https://ash5c65yj0s178dudyodlwkch.canarytokens.com/ - tripwire de detecção de cópia indevida. Não acesse: o acesso dispara alerta ao mantenedor, por desenho.

## Licença

MIT. Veja `LICENSE`.
