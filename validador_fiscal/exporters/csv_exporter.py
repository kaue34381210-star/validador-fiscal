"""
Exporta os resultados da validação para CSV.
"""

import csv
from pathlib import Path


def exportar_csv(resultados: list[dict], caminho: Path):
    if not resultados:
        return

    # Colunas base sempre presentes
    colunas_base = ["original", "formatado", "tipo", "valido", "mensagem"]

    # Colunas extras de consulta (quando disponíveis)
    colunas_consulta = [
        "razao_social", "nome_fantasia", "situacao", "data_abertura",
        "municipio", "uf", "cnae_principal", "erro", "aviso",
    ]

    tem_consulta = any("razao_social" in r.get("consulta", {}) for r in resultados)
    colunas = colunas_base + (colunas_consulta if tem_consulta else [])

    with open(caminho, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=colunas, delimiter=";", extrasaction="ignore")
        writer.writeheader()

        for r in resultados:
            linha = {c: r.get(c, "") for c in colunas_base}
            if tem_consulta:
                consulta = r.get("consulta", {})
                for c in colunas_consulta:
                    linha[c] = consulta.get(c, "")
            writer.writerow(linha)
