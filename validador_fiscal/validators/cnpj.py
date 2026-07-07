"""
Validação de CNPJ por cálculo de dígitos verificadores.
"""

import re


def limpar(cnpj: str) -> str:
    return re.sub(r"\D", "", cnpj)


def formatar(cnpj: str) -> str:
    c = limpar(cnpj)
    if len(c) != 14:
        return cnpj
    return f"{c[:2]}.{c[2:5]}.{c[5:8]}/{c[8:12]}-{c[12:]}"


def validar(cnpj: str) -> tuple[bool, str]:
    c = limpar(cnpj)

    if len(c) != 14:
        return False, "CNPJ deve ter 14 dígitos"

    if len(set(c)) == 1:
        return False, "CNPJ inválido (todos os dígitos iguais)"

    # Primeiro dígito verificador
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma = sum(int(c[i]) * pesos1[i] for i in range(12))
    resto = soma % 11
    d1 = 0 if resto < 2 else 11 - resto

    if d1 != int(c[12]):
        return False, "Dígito verificador inválido"

    # Segundo dígito verificador
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma = sum(int(c[i]) * pesos2[i] for i in range(13))
    resto = soma % 11
    d2 = 0 if resto < 2 else 11 - resto

    if d2 != int(c[13]):
        return False, "Dígito verificador inválido"

    return True, "CNPJ válido"
