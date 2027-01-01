"""Técnicas antecipatórias: metamórfico, diferencial e golden."""

from fastapi.testclient import TestClient

from nfse_simples_janeiro_api.app import app
from nfse_simples_janeiro_api.core.regra import calendario, consultar

cliente = TestClient(app)


def _base(**kw):
    entrada = {"regime": "simples", "documento": "nfse", "data_emissao": "2027-01-01"}
    entrada.update(kw)
    return entrada


def test_metamorfico_servico_e_dia_na_janela_nao_mudam_situacao():
    # Relação metamórfica: variar serviço livre e o dia dentro de
    # janeiro e fevereiro mantém informar sem cobrar.
    for servico in ["", "consultoria", "a" * 200]:
        for dia in ["2027-01-01", "2027-01-15", "2027-02-28"]:
            r = consultar(_base(servico=servico, data_emissao=dia))
            assert r["situacao"] == "informar-sem-cobrar"
            assert r["informar_ibs_cbs"] is True
            assert r["cobrar_cbs_ibs"] is False


def test_metamorfico_deslocar_um_ano_preserva_ordem_dos_marcos():
    antes = consultar(_base(data_emissao="2026-12-31"))["situacao"]
    janeiro = consultar(_base(data_emissao="2027-01-01"))["situacao"]
    marco = consultar(_base(data_emissao="2027-03-01"))["situacao"]
    assert [antes, janeiro, marco] == [
        "antes-da-obrigacao",
        "informar-sem-cobrar",
        "informar-e-cobrar",
    ]


def test_diferencial_get_post_e_nucleo_concordam():
    # Diferencial: três caminhos, GET, POST e núcleo puro, mesma resposta.
    params = {"regime": "simples", "documento": "nfse", "data_emissao": "2027-02-10"}
    via_get = cliente.get("/v1/obrigacao", params=params).json()
    via_post = cliente.post("/v1/obrigacao", json=params).json()
    via_nucleo = consultar(params)
    assert via_get == via_post == via_nucleo


def test_golden_calendario_versionado():
    # Golden: saída esperada congelada, mudança de marco quebra aqui.
    assert [(m["data"], m["titulo"]) for m in calendario()["marcos"]] == [
        ("2026-11-11", "Ato Conjunto RFB/CGIBS nº 7/2026"),
        ("2026-12-21", "STF homologa o adiamento da cobrança"),
        ("2027-01-01", "NFS-e do Simples informa IBS e CBS"),
        ("2027-03-01", "Começa a cobrança"),
    ]
