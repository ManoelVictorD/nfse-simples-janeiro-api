"""Falha alto quando o frescor vence."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from nfse_simples_janeiro_api.core.dados import carregar_frescor, frescor_vencido  # noqa: E402

if __name__ == "__main__":
    frescor = carregar_frescor()
    print(f"frescor: atualizado em {frescor['atualizado_em']}, válido até {frescor['valido_ate']}")
    if frescor_vencido():
        print("FRESCOR VENCIDO: reconferir fontes e atualizar data/frescor.json")
        raise SystemExit(1)
    print("frescor OK")
