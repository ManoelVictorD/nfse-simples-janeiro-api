"""Estados da demonstração: carregando, vazio e erro com recuperação."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_demo_tem_carregando_vazio_e_erro():
    js = (RAIZ / "demo" / "app.js").read_text(encoding="utf-8")
    css = (RAIZ / "demo" / "styles.css").read_text(encoding="utf-8")
    assert "carregando" in js and "aria-busy" in js and "skeleton" in js
    assert "vazio" in js and "Escolha a data" in js
    assert "erro" in js and "Tentar de novo" in js
    assert ".skeleton" in css and "forced-colors" in css
