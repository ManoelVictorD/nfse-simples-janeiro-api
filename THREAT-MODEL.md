# Modelo de ameaças: NFS-e Simples Janeiro API

## Ativos

Confiança de quem decide com a resposta, integridade da regra e das fontes, e qualquer dado que o produto processa.

## Ameaças e controles

| Ameaça | Controle |
|---|---|
| Resposta inventada fora do recorte | Fora do recorte responde conferir, com teste de tabela de decisão |
| Regra vencida como atual | Frescor com validade até 31/03/2027, teste e workflow reprovam vencido |
| Entrada hostil | Validação tipada, limites de tamanho, erro legível, fuzz |
| SSRF por webhook ou URL | URL interna recusada e nenhum disparo neste processo |
| Vazamento entre usuários | Isolamento por dono ou tenant provado em teste, quando aplicável |
| Segredo em código | Gitleaks, secret scanning com push protection, token só como hash |
| Supply chain | Lock de dependências com hashes, Dependabot, pip-audit, Trivy, Semgrep, CodeQL, SBOM |
| Cópia indevida | Canário A49 abaixo |

## Canário

- **Canary token (A49) plantado em 31/12/2026:** https://ash5c65yj0s178dudyodlwkch.canarytokens.com/ - tripwire de detecção. Não acesse: o acesso dispara alerta ao mantenedor, por desenho.


## Catálogo A57 a A64 aplicado a esta API

| Item | Leitura neste produto | Controle com evidência |
|---|---|---|
| A57 cobertura por catálogo autoritativo | Ameaças acima são a matriz viva: resposta inventada, regra vencida, entrada hostil, SSRF, vazamento, segredo, supply chain e cópia | Revisão a cada rota nova, com inventário em `docs/inventario-api.json` reprovando rota sem registro |
| A58 ASVS por nível de risco | Nível 2 na borda pública: validação tipada, erro sem detalhe interno e webhook sem rede interna | Handlers de erro em `src/nfse_simples_janeiro_api/app.py` com log interno e resposta fixa |
| A59 LLM, agente e MCP | Sem modelo nem agente chamando ferramenta: a API responde regra datada e recusa fora do recorte | N/A para agência de modelo, sem superfície; entrada é dado validado, nunca instrução |
| A60 KEV cruzado com inventário | Dependências com hashes cruzadas com alertas: FastAPI, Uvicorn e Pydantic são o inventário crítico | pip-audit, Dependabot e SBOM no CI sobre `requirements.txt` |
| A61 SLSA e proveniência | Release e imagem saem do CI, sem artefato manual | Workflows pinados por SHA e `Dockerfile` versionado |
| A62 superfícies cloud, K8s, IoT, mobile e desktop | Só API HTTP e demonstração estática: sem K8s, IoT, mobile nativo ou desktop | N/A justificado para essas superfícies, sem manifesto nem binário neste repo |
| A63 humano, social, insider e físico | Risco humano é confundir informar com cobrar no feriado de janeiro | Alerta de calendário na resposta e na demonstração, com norma e fonte em cada consulta |
| A64 detecção e resposta exercitada | Drill de rollback e erro sem stack exercitados em 31/12/2026 | `scripts/drill_rollback.py`, `tests/test_erros_sem_stack.py` e runbook fiscal em `docs/RUNBOOK.md` |

## A65, matriz de testes por camada

Camadas, comandos e estado honesto em
[docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md), incluindo falha de
rede simulada, inventário OpenAPI e técnicas antecipatórias.
