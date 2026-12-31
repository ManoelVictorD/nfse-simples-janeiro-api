import json
from datetime import date

from nfse_simples_janeiro_api.cli import main
from nfse_simples_janeiro_api.core.dados import carregar_frescor, frescor_vencido


def test_cli_consultar(capsys):
    assert main(["consultar", "--data", "2027-01-01"]) == 0
    saida = json.loads(capsys.readouterr().out)
    assert saida["situacao"] == "informar-sem-cobrar"


def test_cli_calendario(capsys):
    assert main(["calendario"]) == 0
    assert len(json.loads(capsys.readouterr().out)["marcos"]) == 4


def test_frescor():
    frescor = carregar_frescor()
    assert frescor["valido_ate"] == "2027-03-31"
    assert frescor_vencido(date(2026, 12, 31)) is False
    assert frescor_vencido(date(2027, 4, 1)) is True
