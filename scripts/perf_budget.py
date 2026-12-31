"""Orçamento de performance: demo leve e núcleo rápido."""

import gzip
import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))
from nfse_simples_janeiro_api.core.regra import consultar  # noqa: E402

ENTRADA = {"regime": "simples", "documento": "nfse", "data_emissao": "2027-01-01"}


def medir() -> None:
    consultar(ENTRADA)


LIMITE_DEMO_GZIP = 60000
LIMITE_NUCLEO_MS = 50.0


def main() -> int:
    total = 0
    for nome in ("index.html", "styles.css", "app.js"):
        bruto = (RAIZ / "demo" / nome).read_bytes()
        total += len(gzip.compress(bruto))
    print(f"demo total gzip: {total} (limite {LIMITE_DEMO_GZIP})")
    amostras = []
    for _ in range(500):
        inicio = time.perf_counter()
        medir()
        amostras.append((time.perf_counter() - inicio) * 1000)
    amostras.sort()
    p95 = amostras[int(len(amostras) * 0.95)]
    print(f"núcleo p95: {p95:.3f} ms (limite {LIMITE_NUCLEO_MS} ms)")
    ok = total <= LIMITE_DEMO_GZIP and p95 <= LIMITE_NUCLEO_MS
    print("performance OK" if ok else "performance FORA DO ORÇAMENTO")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
