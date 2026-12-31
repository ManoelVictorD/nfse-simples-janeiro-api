"""Console-check real da demo: console silencioso e estados exercidos.

Sobe a demo local, escuta console e pageerror no navegador e exercita
os estados reais do produto na demo, além do exemplo inicial. Qualquer erro de console
ou estado quebrado reprova com saida 1.
"""

from __future__ import annotations

import functools
import http.server
import os
import threading
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def main() -> int:
    from playwright.sync_api import sync_playwright

    manipulador = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(RAIZ / "demo")
    )
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_port}/index.html"
    problemas: list[str] = []
    with sync_playwright() as playwright:
        executavel = os.environ.get("QA_CHROMIUM_PATH")
        navegador = playwright.chromium.launch(executable_path=executavel or None)
        pagina = navegador.new_page(viewport={"width": 390, "height": 844})
        erros: list[str] = []
        pagina.on("console", lambda msg: erros.append(msg.text) if msg.type == "error" else None)
        pagina.on("pageerror", lambda exc: erros.append(str(exc)))
        pagina.goto(url)
        pagina.wait_for_timeout(300)

        # exemplo inicial: NFS-e do Simples em 01/01/2027
        pagina.click("button[type=submit]")
        pagina.wait_for_timeout(200)
        resultado = pagina.text_content("#resultado") or ""
        if "informar sem cobrar" not in resultado:
            problemas.append(f"exemplo inicial nao calculou: {resultado[:160]}")

        # fora do recorte: outro regime nao recebe veredito inventado
        pagina.select_option("#regime", "mei")
        pagina.click("button[type=submit]")
        pagina.wait_for_timeout(200)
        resultado = pagina.text_content("#resultado") or ""
        if "conferir fora do recorte" not in resultado:
            problemas.append(f"fora do recorte sem aviso legivel: {resultado[:160]}")

        # cobranca vigente a partir de 01/03/2027
        pagina.select_option("#regime", "simples")
        pagina.fill("#data", "2027-03-01")
        pagina.click("button[type=submit]")
        pagina.wait_for_timeout(200)
        resultado = pagina.text_content("#resultado") or ""
        if "informar e cobrar" not in resultado:
            problemas.append(f"cobranca de marco nao apareceu: {resultado[:160]}")

        if erros:
            problemas.append(f"console com erros: {erros}")
        navegador.close()
        servidor.shutdown()
    if problemas:
        print("CONSOLE-CHECK REPROVADO:")
        for problema in problemas:
            print(" -", problema)
        return 1
    print("console-check OK: console silencioso e estados do produto exercidos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
