"""Regra pura da obrigação da NFS-e do Simples em janeiro de 2027.

Recorte declarado e datado: cobrança de CBS, IBS e Imposto Seletivo
adiada para 01/03/2027 (STF, homologado em 21/12/2026); NFS-e da maior
parte dos serviços do Simples Nacional informando IBS e CBS desde
01/01/2027 (Ato Conjunto RFB/CGIBS nº 7, de 11/11/2026). Fora do
recorte, a resposta é conferir, nunca inventar obrigação.
"""

from __future__ import annotations

from datetime import date

INFORMAR_DESDE = date(2027, 1, 1)
COBRAR_DESDE = date(2027, 3, 1)
REGIMES = ("simples", "mei", "lucro-presumido", "lucro-real")
DOCUMENTOS = ("nfse", "nfe", "nfce", "cte", "mdfe")

FONTES = [
    {
        "id": "ato-conjunto-7",
        "nome": "Ato Conjunto RFB/CGIBS nº 7, de 11/11/2026",
        "fonte": "A NFS-e da maior parte dos serviços do Simples Nacional passa a informar "
        "IBS e CBS em 01/01/2027, inclusive nos feriados (Conta Azul, 22/12/2026)",
        "data_fonte": "2026-11-11",
        "data_conferencia": "2026-12-31",
    },
    {
        "id": "stf-adiamento",
        "nome": "STF, adiamento homologado em 21/12/2026",
        "fonte": "Cobrança de CBS, IBS e Imposto Seletivo adiada para 01/03/2027 "
        "(STF via análises de 21 e 22/12/2026)",
        "data_fonte": "2026-12-21",
        "data_conferencia": "2026-12-31",
    },
]


def _parse_data(valor: object) -> date:
    if isinstance(valor, date):
        return valor
    if isinstance(valor, str):
        return date.fromisoformat(valor)
    raise ValueError("data_emissao deve ser data ISO (AAAA-MM-DD)")


def consultar(entrada: dict) -> dict:
    """Responde a obrigação para regime, documento, serviço e data."""
    regime = str(entrada.get("regime", "")).strip().lower()
    documento = str(entrada.get("documento", "")).strip().lower()
    servico = str(entrada.get("servico", "")).strip()[:120]
    emissao = _parse_data(entrada.get("data_emissao"))
    if regime not in REGIMES:
        raise ValueError(f"regime fora do recorte: use um de {', '.join(REGIMES)}")
    if documento not in DOCUMENTOS:
        raise ValueError(f"documento fora do recorte: use um de {', '.join(DOCUMENTOS)}")

    no_recorte = regime == "simples" and documento == "nfse"
    informar = None
    cobrar = emissao >= COBRAR_DESDE
    if no_recorte:
        informar = emissao >= INFORMAR_DESDE
    if no_recorte and informar and not cobrar:
        situacao = "informar-sem-cobrar"
        alerta = (
            "Janeiro e fevereiro de 2027: a NFS-e do Simples informa IBS e CBS, "
            "mas a cobrança só começa em 01/03/2027. Confundir os calendários "
            "emite errado no feriado."
        )
    elif no_recorte and informar and cobrar:
        situacao = "informar-e-cobrar"
        alerta = "Informação e cobrança vigentes. Confira alíquota e destaque na norma do período."
    elif no_recorte:
        situacao = "antes-da-obrigacao"
        alerta = (
            "Antes de 01/01/2027 a informação de IBS e CBS na NFS-e do Simples ainda "
            "não é exigida neste recorte. Prepare o emissor agora."
        )
    else:
        situacao = "conferir-fora-do-recorte"
        alerta = (
            "Este recorte cobre NFS-e do Simples Nacional. Para outro regime ou "
            "documento, confira a norma específica: esta API não inventa obrigação."
        )
    return {
        "regime": regime,
        "documento": documento,
        "servico": servico or None,
        "data_emissao": emissao.isoformat(),
        "situacao": situacao,
        "informar_ibs_cbs": informar,
        "cobrar_cbs_ibs": cobrar,
        "informar_desde": INFORMAR_DESDE.isoformat(),
        "cobrar_desde": COBRAR_DESDE.isoformat(),
        "norma": "Ato Conjunto RFB/CGIBS nº 7/2026 e adiamento homologado pelo STF em 21/12/2026",
        "alerta": alerta,
        "fontes": FONTES,
        "frescor": {"atualizado_em": "2026-12-31", "valido_ate": "2027-03-31"},
    }


def calendario() -> dict:
    return {
        "marcos": [
            {
                "data": "2026-11-11",
                "titulo": "Ato Conjunto RFB/CGIBS nº 7/2026",
                "detalhe": "Define a informação de IBS e CBS na NFS-e do Simples "
                "a partir de 01/01/2027.",
            },
            {
                "data": "2026-12-21",
                "titulo": "STF homologa o adiamento da cobrança",
                "detalhe": "Cobrança de CBS, IBS e Imposto Seletivo para 01/03/2027.",
            },
            {
                "data": "2027-01-01",
                "titulo": "NFS-e do Simples informa IBS e CBS",
                "detalhe": "Vale inclusive para emissão automática nos feriados "
                "de 1º e 2 de janeiro.",
            },
            {
                "data": "2027-03-01",
                "titulo": "Começa a cobrança",
                "detalhe": "CBS, IBS e Imposto Seletivo passam a ser cobrados "
                "no calendário adiado.",
            },
        ],
        "fontes": FONTES,
        "frescor": {"atualizado_em": "2026-12-31", "valido_ate": "2027-03-31"},
    }
