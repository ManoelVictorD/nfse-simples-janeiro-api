from datetime import date

import pytest
from fastapi.testclient import TestClient

from nfse_simples_janeiro_api.app import app
from nfse_simples_janeiro_api.core.regra import consultar
from nfse_simples_janeiro_api.core.webhook import Assinaturas


def test_data_como_objeto_e_tipo_invalido():
    r = consultar({"regime": "simples", "documento": "nfse", "data_emissao": date(2027, 1, 1)})
    assert r["situacao"] == "informar-sem-cobrar"
    with pytest.raises(ValueError):
        consultar({"regime": "simples", "documento": "nfse", "data_emissao": 20270101})


def test_post_data_invalida_422():
    cliente = TestClient(app)
    r = cliente.post(
        "/v1/obrigacao", json={"regime": "simples", "documento": "nfse", "data_emissao": "lixo"}
    )
    assert r.status_code == 422


def test_webhook_total():
    assinaturas = Assinaturas()
    assert assinaturas.total() == 0
    assinaturas.assinar("https://exemplo.com.br/hook", ["regra.mudou"])
    assert assinaturas.total() == 1
