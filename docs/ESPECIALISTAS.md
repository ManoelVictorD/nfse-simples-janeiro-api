# Especialistas: NFS-e Simples Janeiro API

Segurança de aplicação, privacidade, dados e frescor, performance, acessibilidade da demonstração e operação, com evidência executável em testes, scripts e CI.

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
