"""Assinatura de webhook de mudança de regra, sem SSRF.

A API nunca chama a URL assinada neste processo: registra a assinatura
com hash do segredo e devolve o identificador. O disparo é trabalho de
um despachante separado, com lista fechada e sem rede interna.
"""

from __future__ import annotations

import hashlib
import secrets
from urllib.parse import urlparse


class Assinaturas:
    def __init__(self) -> None:
        self._itens: dict[str, dict] = {}

    def assinar(self, url: str, eventos: list[str]) -> dict:
        partes = urlparse(url)
        if partes.scheme != "https" or not partes.netloc:
            raise ValueError("url do webhook deve ser https pública")
        host = partes.hostname or ""
        if host in ("localhost",) or host.startswith(("127.", "10.", "192.168.", "172.16.")):
            raise ValueError("url do webhook não pode apontar para rede interna")
        eventos_validos = [e for e in eventos if e in ("regra.mudou", "frescor.venceu")]
        if not eventos_validos:
            raise ValueError("informe ao menos um evento válido")
        identificador = secrets.token_hex(8)
        segredo = secrets.token_hex(16)
        self._itens[identificador] = {
            "url": url,
            "eventos": eventos_validos,
            "segredo_hash": hashlib.sha256(segredo.encode()).hexdigest(),
        }
        return {"id": identificador, "eventos": eventos_validos, "segredo": segredo}

    def total(self) -> int:
        return len(self._itens)
