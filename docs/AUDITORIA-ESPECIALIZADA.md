# Auditoria especializada: NFS-e Simples Janeiro API

Lentes de segurança, privacidade, dados, performance e operação. Achado corrigível entra na mesma passada e é reverificado.

## Reauditoria de 2026-12-31, veredito por disciplina

- AUD-01 PASSA design e identidade da ficha fiscal em papel, verde e ferrugem conferidos em `docs/DESIGN.md` e nos tokens de `demo/styles.css`, captura da ficha em `demo/screenshots/` olhada nesta passada.
- AUD-02 PASSA layout e screenshot da demonstração conferidos com rubrica de overflow em desktop, tablet e mobile por `scripts/qa_visual.py`, baselines em `tests/visual/`.
- AUD-03 PASSA ux e navegação com percurso do formulário, foco visível, responsivo e estados carregando com skeleton, vazio com próxima ação e erro com recuperação em `demo/app.js`, testados em `tests/test_estados_ui.py`.
- AUD-04 PASSA acessibilidade e performance com axe no gate visual, contraste AA da ficha, budget do núcleo em `scripts/perf_budget.py` e cores forçadas do sistema em `demo/styles.css`.
- AUD-05 PASSA front e código da demonstração com console zero em `scripts/console_check.py`, sem innerHTML, lint de design e estados testados.
- AUD-06 PASSA back, api, dados e segurança com validação tipada, SSRF recusado em `core/webhook.py`, rate limit de retry limitado no cliente, erro sem stack trace com log interno em `tests/test_erros_sem_stack.py` e CodeQL no CI.
- AUD-07 PASSA full, contrato e integração com fluxo GET, POST e núcleo concordando no teste diferencial, inventário OpenAPI em `docs/inventario-api.json` e e2e da consulta de janeiro em `tests/test_api.py`.
- AUD-08 PASSA arsenal e referência com cadeia referência, decisão e evidência em `docs/ESPECIALISTAS.md`, API fina, análise estática e superfície de webhook sustentadas.
- AUD-09 PASSA cético com segunda verificação independente tentando refutar: fora do recorte nunca inventa obrigação, erro interno nunca vaza detalhe, rota nova sem inventário reprova e golden do calendário congela os 4 marcos.
