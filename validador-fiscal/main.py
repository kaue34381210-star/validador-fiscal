#!/usr/bin/env python3
"""
Validador Fiscal CLI
Valida CNPJ e CPF com verificação de dígitos e consulta à Receita Federal.
"""

import argparse
import sys
from pathlib import Path
from validador_fiscal.processador import Processador


def main():
    parser = argparse.ArgumentParser(
        prog="validador-fiscal",
        description="Valida CNPJ/CPF e consulta dados na Receita Federal",
        formatter_class=argparse.RawTextHelpFormatter,
    )

    parser.add_argument(
        "entrada",
        type=str,
        nargs="?",
        help="CNPJ ou CPF para validar (ex: 11.222.333/0001-81)",
    )

    parser.add_argument(
        "--arquivo",
        type=str,
        help="Arquivo .txt ou .csv com lista de CNPJ/CPF (um por linha)",
    )

    parser.add_argument(
        "--consulta",
        action="store_true",
        help="Consulta dados na Receita Federal após validar",
    )

    parser.add_argument(
        "--saida",
        type=str,
        help="Salva resultado em CSV (ex: resultado.csv)",
    )

    parser.add_argument(
        "--formato",
        choices=["tabela", "json", "csv"],
        default="tabela",
        help="Formato de exibição no terminal (padrão: tabela)",
    )

    parser.add_argument(
        "--silencioso",
        action="store_true",
        help="Exibe apenas o resultado final",
    )

    args = parser.parse_args()

    if not args.entrada and not args.arquivo:
        parser.print_help()
        sys.exit(1)

    proc = Processador(
        entrada=args.entrada,
        arquivo=Path(args.arquivo) if args.arquivo else None,
        consulta=args.consulta,
        saida=Path(args.saida) if args.saida else None,
        formato=args.formato,
        silencioso=args.silencioso,
    )

    proc.executar()


if __name__ == "__main__":
    main()
