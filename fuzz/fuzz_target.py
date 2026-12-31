"""Fuzz da regra: entrada qualquer nunca quebra o contrato."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from nfse_simples_janeiro_api.core.regra import consultar  # noqa: E402

random.seed(20261231)
for _ in range(6000):
    entrada = {
        "regime": random.choice(["simples", "mei", "lucro-real", "x", "", None]),
        "documento": random.choice(["nfse", "nfe", "x", "", None]),
        "servico": random.choice(["consultoria", "", "x" * 300, None]),
        "data_emissao": random.choice(["2026-12-31", "2027-01-01", "2027-03-01", "lixo", None]),
    }
    try:
        resultado = consultar(entrada)
        assert resultado["situacao"]
        assert resultado["fontes"]
    except (ValueError, TypeError):
        pass
print("fuzz OK: 6000 entradas sem exceção fora do contrato")
