"""CLI da NFS-e Simples Janeiro API."""

from __future__ import annotations

import argparse
import json

from .core.regra import calendario, consultar


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="nfse-simples-janeiro-api")
    sub = parser.add_subparsers(dest="comando", required=True)
    consulta = sub.add_parser("consultar")
    consulta.add_argument("--regime", default="simples")
    consulta.add_argument("--documento", default="nfse")
    consulta.add_argument("--servico", default="")
    consulta.add_argument("--data", required=True)
    sub.add_parser("calendario")
    args = parser.parse_args(argv)
    if args.comando == "calendario":
        print(json.dumps(calendario(), ensure_ascii=False, indent=2))
        return 0
    resultado = consultar(
        {
            "regime": args.regime,
            "documento": args.documento,
            "servico": args.servico,
            "data_emissao": args.data,
        }
    )
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
