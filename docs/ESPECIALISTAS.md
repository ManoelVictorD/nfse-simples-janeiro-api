# Especialistas por disciplina: NFS-e Simples Janeiro API

| Disciplina | Veredito | Evidência neste produto |
|---|---|---|
| ESP-01 Produto e requisitos | PASSA | dor de informar em janeiro sem cobrar até março, recorte e limites em `docs/PRODUTO.md` |
| ESP-02 Arquitetura | PASSA | API fina em `app.py` sobre núcleo puro em `core/regra.py`, webhook e dados separados |
| ESP-03 UX e UI | PASSA | formulário com estados carregando, vazio e erro com recuperação na demonstração |
| ESP-04 Front-end | PASSA | demonstração sem innerHTML, CSP fechada e cores forçadas do sistema em `demo/styles.css` |
| ESP-05 Back-end e API | PASSA | contrato OpenAPI inventariado em `docs/inventario-api.json`, erro fixo sem stack trace, validação tipada |
| ESP-06 Dados e BI | PASSA | regra e frescor versionados em `data/`, contrato em `scripts/contrato_dados.py`, dicionário em `docs/DICIONARIO-DE-DADOS.md` |
| ESP-07 Mobile e PWA | PASSA | demonstração responsiva com alvos de 44px, sem app nativo, matriz em `docs/MOBILE.md` |
| ESP-08 Desktop | N/A | sem aplicativo desktop empacotado: superfície inexistente |
| ESP-09 IoT e embarcados | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 Cloud e SRE | PASSA | SLO com alvo e orçamento de erro em `docs/SLO.md`, healthz, uptime e rollback exercitado |
| ESP-11 Ofensiva | PASSA | superfície mapeada: SSRF de webhook, entrada hostil e erro verboso, todos com teste de recusa |
| ESP-12 AppSec | PASSA | CodeQL, Semgrep, Trivy, Gitleaks, pip-audit e SBOM no CI, dependências com hashes |
| ESP-13 LGPD e IA Aplicada | PASSA | sem dado pessoal na consulta, segredo de webhook só como hash, `PRIVACY.md` declara o tratamento |
| ESP-14 QA | PASSA | matriz A65 com metamórfico, diferencial, golden, fuzz, mutação e falha de rede simulada |
| ESP-15 Performance | PASSA | orçamento do núcleo em `scripts/perf_budget.py`, resposta sem estado por consulta |
| ESP-16 Acessibilidade | PASSA | skip link, foco visível, axe no gate visual e cores forçadas do sistema |
| ESP-17 Código limpo | PASSA | ruff, formato e mypy no CI, cache de ferramenta fora da árvore pelo `.gitignore` |
| ESP-18 Documentação e DX | PASSA | README com uso da API e da CLI, inventário de rotas e OpenAPI conferíveis |
| ESP-19 Release e supply chain | PASSA | release pelo CI, imagem versionada, SBOM e actions pinadas por SHA |
| ESP-20 Observabilidade | PASSA | healthz com frescor, log interno de erro completo e uptime da demonstração |
| ESP-21 Dados, ML e IA Aplicada | PASSA | dataset card em `docs/DATASET-CARD.md`, regra datada com fonte, sem modelo treinado para avaliar |

## Arsenal aplicado (referência, decisão, evidência)

Ordem de Manoel em 31/12/2026: arsenal é para aplicar, não para colecionar.
Referências de ~/workspace/referencias-github-arsenal.md e da fila A108 da
varredura de 31/12/2026, com a decisão que cada uma sustentou neste produto.

- **go-chi/chi e apache/apisix (A108, back-end)**
  - Decisão: API fina sobre núcleo puro: rota valida e delega, regra mora fora do transporte.
  - Evidência: src/nfse_simples_janeiro_api/app.py fino sobre core/regra.py; tests/test_api.py.
- **phpstan/phpstan (A108, análise estática)**
  - Decisão: Tipos e lint reprovando no nascimento, não depois.
  - Evidência: mypy e ruff em pyproject.toml; 8 arquivos sem erro de tipo na verificação local.
- **projectdiscovery/nuclei (arsenal, AppSec)**
  - Decisão: Superfície de webhook tratada como vetor: URL interna recusada, sem SSRF.
  - Evidência: core/webhook.py e tests/test_api.py com localhost e IP privado recusados.
