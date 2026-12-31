"""Contrato dos JSON versionados: forma, fontes e frescor."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def validar(raiz: Path = RAIZ) -> list[str]:
    problemas: list[str] = []
    regra = json.loads((raiz / "data" / "regra.json").read_text(encoding="utf-8"))
    frescor = json.loads((raiz / "data" / "frescor.json").read_text(encoding="utf-8"))
    for campo in ("atualizado_em", "fontes", "regra", "versao_dados"):
        if campo not in regra:
            problemas.append(f"regra.json sem {campo}")
    fontes = regra.get("fontes") or []
    if not 1 <= len(fontes) <= 20:
        problemas.append("fontes fora do volume esperado")
    for fonte in fontes:
        for campo in ("id", "nome", "fonte", "data_fonte", "data_conferencia"):
            if not fonte.get(campo):
                problemas.append(f"fonte sem {campo}")
    try:
        atualizado = date.fromisoformat(frescor["atualizado_em"])
        valido = date.fromisoformat(frescor["valido_ate"])
        if not 1 <= (valido - atualizado).days <= 120:
            problemas.append("validade de frescor fora de 1 a 120 dias")
    except (KeyError, ValueError):
        problemas.append("frescor sem datas ISO válidas")
    return problemas


if __name__ == "__main__":
    problemas = validar()
    if problemas:
        print("contrato de dados REPROVOU:")
        for problema in problemas:
            print("-", problema)
        raise SystemExit(1)
    print("contrato de dados OK")
