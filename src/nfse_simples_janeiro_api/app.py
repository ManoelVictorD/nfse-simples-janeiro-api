"""API FastAPI da obrigação da NFS-e do Simples em janeiro de 2027."""

from __future__ import annotations

import logging

from fastapi import FastAPI, Query, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .core.dados import carregar_frescor, frescor_vencido
from .core.regra import calendario, consultar
from .core.webhook import Assinaturas

logger = logging.getLogger("nfse_simples_janeiro_api")

app = FastAPI(
    title="NFS-e Simples Janeiro API",
    description="Obrigação de informar IBS e CBS na NFS-e do Simples, separada da cobrança.",
    version="1.0.0",
)
assinaturas = Assinaturas()


def _erro(status: int, codigo: str, mensagem: str) -> JSONResponse:
    """Resposta de erro fixa, sem texto de exceção para o cliente."""
    return JSONResponse(status_code=status, content={"erro": mensagem, "codigo": codigo})


@app.exception_handler(ValueError)
async def erro_de_regra(request: Request, exc: ValueError) -> JSONResponse:
    # Detalhe completo só no log interno do servidor, nunca na resposta.
    logger.warning("entrada fora do recorte em %s", request.url.path, exc_info=exc)
    return _erro(
        422,
        "fora-do-recorte",
        "Entrada fora do recorte ou inválida: confira regime, documento, "
        "data_emissao e, no webhook, a URL https pública e os eventos.",
    )


@app.exception_handler(RequestValidationError)
async def erro_de_validacao(request: Request, exc: RequestValidationError) -> JSONResponse:
    logger.warning("validação recusada em %s", request.url.path, exc_info=exc)
    return _erro(422, "validacao", "Corpo ou parâmetros inválidos: confira os campos exigidos.")


@app.exception_handler(Exception)
async def erro_interno(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("falha interna em %s", request.url.path, exc_info=exc)
    return _erro(500, "interno", "Falha interna inesperada. Tente de novo em instantes.")


class Consulta(BaseModel):
    regime: str = Field(examples=["simples"])
    documento: str = Field(examples=["nfse"])
    servico: str = Field(default="", max_length=120)
    data_emissao: str = Field(examples=["2027-01-01"])


class Assinatura(BaseModel):
    url: str
    eventos: list[str] = Field(default=["regra.mudou"])


@app.middleware("http")
async def cabecalhos(request: Request, call_next):
    resposta = await call_next(request)
    resposta.headers["X-Content-Type-Options"] = "nosniff"
    resposta.headers["X-Frame-Options"] = "DENY"
    resposta.headers["Referrer-Policy"] = "no-referrer"
    resposta.headers["Cache-Control"] = "no-store"
    return resposta


@app.get("/healthz")
def healthz() -> dict:
    return {"ok": True, "frescor_vencido": frescor_vencido()}


@app.get("/v1/obrigacao")
def obrigacao_get(
    regime: str = Query(...),
    documento: str = Query(...),
    servico: str = Query(default=""),
    data_emissao: str = Query(...),
):
    return consultar(
        {
            "regime": regime,
            "documento": documento,
            "servico": servico,
            "data_emissao": data_emissao,
        }
    )


@app.post("/v1/obrigacao")
def obrigacao_post(consulta: Consulta):
    return consultar(consulta.model_dump())


@app.get("/v1/calendario")
def calendario_get() -> dict:
    return calendario()


@app.get("/v1/frescor")
def frescor_get() -> dict:
    frescor = carregar_frescor()
    return {**frescor, "vencido": frescor_vencido()}


@app.post("/v1/webhook/assinar", status_code=201)
def webhook_assinar(assinatura: Assinatura):
    return assinaturas.assinar(assinatura.url, assinatura.eventos)
