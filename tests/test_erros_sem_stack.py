"""Erro ao cliente sem stack trace nem texto de exceção, log interno preservado."""

import logging

from fastapi.testclient import TestClient

from nfse_simples_janeiro_api import app as modulo_app
from nfse_simples_janeiro_api.app import app

cliente = TestClient(app, raise_server_exceptions=False)


def test_erro_de_regra_generico_sem_detalhe_interno(caplog):
    with caplog.at_level(logging.WARNING, logger="nfse_simples_janeiro_api"):
        r = cliente.get(
            "/v1/obrigacao",
            params={"regime": "x", "documento": "nfse", "data_emissao": "2027-01-01"},
        )
    assert r.status_code == 422
    corpo = r.json()
    assert corpo["codigo"] == "fora-do-recorte"
    assert "Traceback" not in r.text
    assert "regime fora do recorte: use um de" not in r.text
    assert "fora do recorte" in caplog.text


def test_webhook_invalido_generico(caplog):
    with caplog.at_level(logging.WARNING, logger="nfse_simples_janeiro_api"):
        r = cliente.post(
            "/v1/webhook/assinar",
            json={"url": "https://127.0.0.1/hook", "eventos": ["regra.mudou"]},
        )
    assert r.status_code == 422
    assert r.json()["codigo"] == "fora-do-recorte"
    assert "rede interna" not in r.text


def test_validacao_sem_eco_da_entrada():
    r = cliente.post("/v1/obrigacao", json={"regime": "simples"})
    assert r.status_code == 422
    assert r.json()["codigo"] == "validacao"
    assert "Traceback" not in r.text


def test_falha_interna_generica_e_log_completo(monkeypatch, caplog):
    def explode(entrada):
        raise RuntimeError("detalhe interno secreto de teste")

    monkeypatch.setattr(modulo_app, "consultar", explode)
    with caplog.at_level(logging.ERROR, logger="nfse_simples_janeiro_api"):
        r = cliente.post(
            "/v1/obrigacao",
            json={"regime": "simples", "documento": "nfse", "data_emissao": "2027-01-01"},
        )
    assert r.status_code == 500
    assert r.json()["codigo"] == "interno"
    assert "secreto" not in r.text
    assert "Traceback" not in r.text
    assert "detalhe interno secreto de teste" in caplog.text
