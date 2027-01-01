# Matriz de testes A65: NFS-e Simples Janeiro API

Camadas reais, com comando. N/A só por superfície inexistente.

| Camada | Comando ou ferramenta | Evidência |
|---|---|---|
| Unidade e tabela de decisão | `coverage run -m pytest -q` | `tests/test_regra.py`, janeiro, março, fora do recorte |
| API e transporte | `pytest -q` com TestClient | `tests/test_api.py`, GET e POST de `/v1/obrigacao`, webhook sem SSRF |
| Erro sem stack trace | `pytest -q` | `tests/test_erros_sem_stack.py`, resposta fixa e log interno completo |
| CLI | `pytest -q` | `tests/test_cli_dados.py`, consultar e calendário |
| Contrato de dados | `python scripts/contrato_dados.py` | Forma, fontes e frescor de `data/regra.json` e `data/frescor.json` |
| Inventário de API e OpenAPI | `python scripts/inventario_api.py` | `docs/inventario-api.json` contra rotas reais, sem API sombra |
| Falha de rede simulada | `pytest -q` | `tests/test_falha_rede.py`, timeout, corte e latência com retry limitado |
| Antecipatórios | `pytest -q` | `tests/test_antecipatorios.py`, metamórfico, diferencial GET contra POST contra núcleo, golden do calendário |
| Estados da demonstração | `pytest -q` | `tests/test_estados_ui.py`, carregando com skeleton, vazio com próxima ação, erro com recuperação |
| Frescor | `python scripts/frescor_check.py` | Validade até 2027-03-31 reprova vencido |
| Fuzz do parser | `python fuzz/fuzz_target.py` | Corpus em `fuzz/corpus/` sobre a entrada da regra |
| Mutação dirigida | `python scripts/mutation_check.py` | Mutantes da regra precisam morrer |
| Performance | `python scripts/perf_budget.py` | Orçamento do núcleo puro medido |
| Lint, formato e tipos | `ruff check .`, `ruff format --check src tests scripts fuzz`, `mypy src` | CI de qualidade |
| Cobertura | `coverage report` com fail_under 95 | `pyproject.toml` |
| Visual, axe e console | `python scripts/qa_visual.py`, `python scripts/console_check.py` | Três tamanhos, axe e console zero da demonstração |
| Segurança e supply chain | CodeQL, Semgrep, Trivy, Gitleaks, SBOM, Scorecard, pip-audit | Workflows pinados por SHA |
| Rollback exercitado | `python scripts/drill_rollback.py` | Drill registrado em `docs/DRILL-ROLLBACK.md` |
| Carga | k6 em `tests/carga.k6.js` contra a API local | Cenário versionado, núcleo sem estado por consulta |
| Firmware e HIL | N/A por superfície inexistente: sem hardware | Nenhum dispositivo neste produto |
| Desktop e mobile nativo | N/A por superfície inexistente: API HTTP e demonstração web responsiva | Sem binário nativo neste repo |
