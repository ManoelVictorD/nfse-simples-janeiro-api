"""Cliente da API com retry limitado e erro tratado.

O transporte é injetável: em produção quem chama passa a função que
faz HTTPS com timeout, em teste passa um transporte falso que simula
timeout, corte de conexão e latência. Falha de rede nunca vira
exceção crua para quem usa: depois das tentativas, volta estado de
erro com a próxima ação.
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable

logger = logging.getLogger("nfse_simples_janeiro_api.cliente")

Transporte = Callable[[str, float], dict]


def consultar_remoto(
    transporte: Transporte,
    url: str,
    tentativas: int = 3,
    timeout_s: float = 5.0,
    espera_s: float = 0.2,
    dormir: Callable[[float], None] = time.sleep,
) -> dict:
    """Consulta com retry limitado diante de timeout ou corte de rede."""
    ultimo_erro: Exception | None = None
    for tentativa in range(1, tentativas + 1):
        try:
            resposta = transporte(url, timeout_s)
            return {"estado": "ok", "tentativas": tentativa, "resposta": resposta}
        except (TimeoutError, ConnectionError, OSError) as erro:
            ultimo_erro = erro
            logger.warning(
                "falha de rede na tentativa %s de %s para %s: %s",
                tentativa,
                tentativas,
                url,
                type(erro).__name__,
            )
            if tentativa < tentativas:
                dormir(espera_s * tentativa)
    return {
        "estado": "erro",
        "tentativas": tentativas,
        "erro": "rede indisponível após tentativas limitadas",
        "tipo": type(ultimo_erro).__name__ if ultimo_erro else "desconhecido",
        "recuperacao": "Confira a conexão e tente de novo; a regra local da CLI segue disponível.",
    }
