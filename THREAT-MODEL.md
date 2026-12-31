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
