"""Injeção de falha de rede: timeout, corte e latência simulados."""

from nfse_simples_janeiro_api.core.cliente import consultar_remoto

URL = "https://exemplo.com.br/v1/obrigacao"


def test_timeout_simulado_retry_limitado_e_erro_tratado():
    chamadas = []

    def transporte(url, timeout):
        chamadas.append((url, timeout))
        raise TimeoutError("simula timeout de rede")

    r = consultar_remoto(transporte, URL, tentativas=3, dormir=lambda s: None)
    assert r["estado"] == "erro"
    assert r["tentativas"] == 3
    assert len(chamadas) == 3
    assert "CLI" in r["recuperacao"]


def test_corte_de_conexao_depois_recupera():
    estado = {"n": 0}

    def transporte(url, timeout):
        estado["n"] += 1
        if estado["n"] < 3:
            raise ConnectionResetError("simula corte de conexão")
        return {"situacao": "informar-sem-cobrar"}

    r = consultar_remoto(transporte, URL, dormir=lambda s: None)
    assert r["estado"] == "ok"
    assert r["tentativas"] == 3
    assert r["resposta"]["situacao"] == "informar-sem-cobrar"


def test_latencia_simulada_respeita_timeout_e_espera_crescente():
    esperas = []
    timeouts = []

    def transporte(url, timeout):
        timeouts.append(timeout)
        raise OSError("simula latência além do limite")

    consultar_remoto(
        transporte, URL, tentativas=3, timeout_s=2.5, espera_s=0.1, dormir=esperas.append
    )
    assert timeouts == [2.5, 2.5, 2.5]
    assert esperas == [0.1, 0.2]
