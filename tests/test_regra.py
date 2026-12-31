import pytest

from nfse_simples_janeiro_api.core.regra import calendario, consultar


def base(**kw):
    entrada = {
        "regime": "simples",
        "documento": "nfse",
        "servico": "consultoria",
        "data_emissao": "2027-01-01",
    }
    entrada.update(kw)
    return entrada


def test_janeiro_informa_sem_cobrar():
    r = consultar(base())
    assert r["situacao"] == "informar-sem-cobrar"
    assert r["informar_ibs_cbs"] is True
    assert r["cobrar_cbs_ibs"] is False


def test_antes_de_janeiro_e_depois_de_marco():
    assert consultar(base(data_emissao="2026-12-31"))["situacao"] == "antes-da-obrigacao"
    marco = consultar(base(data_emissao="2027-03-01"))
    assert marco["situacao"] == "informar-e-cobrar"
    assert marco["cobrar_cbs_ibs"] is True


def test_fora_do_recorte_conferir_sem_inventar():
    for regime, documento in [("mei", "nfse"), ("lucro-real", "nfse"), ("simples", "nfe")]:
        r = consultar(base(regime=regime, documento=documento))
        assert r["situacao"] == "conferir-fora-do-recorte"
        assert r["informar_ibs_cbs"] is None


def test_entrada_invalida():
    with pytest.raises(ValueError):
        consultar(base(regime="inventado"))
    with pytest.raises(ValueError):
        consultar(base(documento="inventado"))
    with pytest.raises(ValueError):
        consultar(base(data_emissao="lixo"))


def test_calendario_e_fontes():
    cal = calendario()
    assert [m["data"] for m in cal["marcos"]] == [
        "2026-11-11",
        "2026-12-21",
        "2027-01-01",
        "2027-03-01",
    ]
    assert all(f["fonte"] and f["data_fonte"] for f in cal["fontes"])
