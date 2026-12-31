"""API FastAPI da obrigação da NFS-e do Simples em janeiro de 2027."""

from __future__ import annotations

from fastapi import FastAPI, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from .core.dados import carregar_frescor, frescor_vencido
from .core.regra import calendario, consultar
from .core.webhook import Assinaturas

app = FastAPI(
    title="NFS-e Simples Janeiro API",
    description="Obrigação de informar IBS e CBS na NFS-e do Simples, separada da cobrança.",
    version="1.0.0",
)
assinaturas = Assinaturas()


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
    try:
        return consultar(
            {
                "regime": regime,
                "documento": documento,
                "servico": servico,
                "data_emissao": data_emissao,
            }
        )
    except ValueError as erro:
        return JSONResponse(status_code=422, content={"erro": str(erro)})


@app.post("/v1/obrigacao")
def obrigacao_post(consulta: Consulta):
    try:
        return consultar(consulta.model_dump())
    except ValueError as erro:
        return JSONResponse(status_code=422, content={"erro": str(erro)})


@app.get("/v1/calendario")
def calendario_get() -> dict:
    return calendario()


@app.get("/v1/frescor")
def frescor_get() -> dict:
    frescor = carregar_frescor()
    return {**frescor, "vencido": frescor_vencido()}


@app.post("/v1/webhook/assinar", status_code=201)
def webhook_assinar(assinatura: Assinatura):
    try:
        return assinaturas.assinar(assinatura.url, assinatura.eventos)
    except ValueError as erro:
        return JSONResponse(status_code=422, content={"erro": str(erro)})
