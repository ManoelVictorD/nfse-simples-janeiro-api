"""Frescor e dados versionados da regra."""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]


def carregar_frescor() -> dict:
    caminho = RAIZ / "data" / "frescor.json"
    return json.loads(caminho.read_text(encoding="utf-8"))


def frescor_vencido(hoje: date | None = None) -> bool:
    frescor = carregar_frescor()
    valido_ate = date.fromisoformat(frescor["valido_ate"])
    return (hoje or date.today()) > valido_ate
