"""
Leitura de arquivos .txt e .csv com listas de CNPJ/CPF.
"""

import csv
import re
from pathlib import Path


def ler_arquivo(caminho: Path) -> list[str]:
    sufixo = caminho.suffix.lower()

    if sufixo == ".csv":
        return _ler_csv(caminho)
    return _ler_txt(caminho)


def _ler_txt(caminho: Path) -> list[str]:
    valores = []
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        linha = linha.strip()
        if linha and not linha.startswith("#"):
            # Pega apenas a parte que parece um CNPJ/CPF
            match = re.search(r"[\d.\-/]+", linha)
            if match:
                valores.append(match.group())
    return valores


def _ler_csv(caminho: Path) -> list[str]:
    valores = []
    with open(caminho, encoding="utf-8", newline="") as f:
        reader = csv.reader(f, delimiter=";")
        for i, row in enumerate(reader):
            if i == 0:
                # Tenta detectar se é cabeçalho
                if row and re.sub(r"\D", "", row[0]) == "":
                    continue
            for cell in row:
                cell = cell.strip()
                digitos = re.sub(r"\D", "", cell)
                if len(digitos) in (11, 14):
                    valores.append(cell)
                    break
    return valores
