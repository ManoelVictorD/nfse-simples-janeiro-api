"""Inventário de API contra API sombra: rota nova sem inventário reprova.

Compara as rotas reais do FastAPI e os caminhos do OpenAPI gerado com
docs/inventario-api.json. Uso: python scripts/inventario_api.py
(confere) ou com --escrever para regenerar o inventário.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

from nfse_simples_janeiro_api.app import app  # noqa: E402

ARQUIVO = RAIZ / "docs" / "inventario-api.json"


def rotas_reais() -> list[dict]:
    rotas = []
    for rota in app.routes:
        metodos = sorted(getattr(rota, "methods", None) or [])
        for metodo in metodos:
            if metodo in ("HEAD", "OPTIONS"):
                continue
            rotas.append({"metodo": metodo, "caminho": rota.path})
    return sorted(rotas, key=lambda r: (r["caminho"], r["metodo"]))


def inventario() -> dict:
    return {
        "openapi": "/openapi.json",
        "versao": app.version,
        "rotas": rotas_reais(),
        "caminhos_openapi": sorted(app.openapi()["paths"].keys()),
    }


def conferir() -> list[str]:
    esperado = json.loads(ARQUIVO.read_text(encoding="utf-8"))
    atual = inventario()
    problemas = []
    if esperado.get("rotas") != atual["rotas"]:
        problemas.append("rotas reais divergem do inventário: rota nova ou removida sem registro")
    if esperado.get("caminhos_openapi") != atual["caminhos_openapi"]:
        problemas.append("caminhos do OpenAPI divergem do inventário")
    return problemas


if __name__ == "__main__":
    if "--escrever" in sys.argv:
        ARQUIVO.write_text(
            json.dumps(inventario(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print("inventário de API escrito em docs/inventario-api.json")
    else:
        problemas = conferir()
        if problemas:
            print("inventário de API REPROVOU:")
            for problema in problemas:
                print("-", problema)
            raise SystemExit(1)
        print("inventário de API OK: rotas e OpenAPI conferem, sem API sombra")
