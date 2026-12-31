from fastapi.testclient import TestClient

from nfse_simples_janeiro_api.app import app

cliente = TestClient(app)


def test_healthz_e_calendario():
    assert cliente.get("/healthz").json()["ok"] is True
    assert len(cliente.get("/v1/calendario").json()["marcos"]) == 4
    assert cliente.get("/v1/frescor").json()["valido_ate"] == "2027-03-31"


def test_obrigacao_get_e_post():
    r = cliente.get(
        "/v1/obrigacao",
        params={"regime": "simples", "documento": "nfse", "data_emissao": "2027-01-01"},
    )
    assert r.status_code == 200
    assert r.json()["situacao"] == "informar-sem-cobrar"
    assert r.headers["x-content-type-options"] == "nosniff"
    r2 = cliente.post(
        "/v1/obrigacao",
        json={"regime": "simples", "documento": "nfse", "data_emissao": "2027-03-05"},
    )
    assert r2.json()["situacao"] == "informar-e-cobrar"


def test_obrigacao_invalida_422():
    r = cliente.get(
        "/v1/obrigacao", params={"regime": "x", "documento": "nfse", "data_emissao": "2027-01-01"}
    )
    assert r.status_code == 422


def test_webhook_sem_ssrf():
    ok = cliente.post(
        "/v1/webhook/assinar",
        json={"url": "https://exemplo.com.br/hook", "eventos": ["regra.mudou"]},
    )
    assert ok.status_code == 201
    assert ok.json()["segredo"]
    for url in [
        "http://exemplo.com.br/hook",
        "https://localhost/hook",
        "https://127.0.0.1/hook",
        "https://192.168.0.1/hook",
    ]:
        r = cliente.post("/v1/webhook/assinar", json={"url": url, "eventos": ["regra.mudou"]})
        assert r.status_code == 422, url
    r = cliente.post(
        "/v1/webhook/assinar", json={"url": "https://exemplo.com.br/hook", "eventos": ["inventado"]}
    )
    assert r.status_code == 422
