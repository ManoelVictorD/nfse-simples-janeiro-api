"""API sombra: toda rota real e todo caminho OpenAPI estão inventariados."""

import json
from pathlib import Path

from nfse_simples_janeiro_api.app import app

RAIZ = Path(__file__).resolve().parents[1]


def test_inventario_cobre_rotas_reais_e_openapi():
    inventario = json.loads((RAIZ / "docs" / "inventario-api.json").read_text(encoding="utf-8"))
    reais = sorted(
        (
            {"metodo": metodo, "caminho": rota.path}
            for rota in app.routes
            for metodo in sorted(getattr(rota, "methods", None) or [])
            if metodo not in ("HEAD", "OPTIONS")
        ),
        key=lambda r: (r["caminho"], r["metodo"]),
    )
    assert inventario["rotas"] == reais
    assert inventario["caminhos_openapi"] == sorted(app.openapi()["paths"].keys())
    assert inventario["openapi"] == "/openapi.json"
