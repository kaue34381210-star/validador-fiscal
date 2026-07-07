"""
Validação de CPF por cálculo de dígitos verificadores.
"""

import re


def limpar(cpf: str) -> str:
    return re.sub(r"\D", "", cpf)


def formatar(cpf: str) -> str:
    c = limpar(cpf)
    if len(c) != 11:
        return cpf
    return f"{c[:3]}.{c[3:6]}.{c[6:9]}-{c[9:]}"


def validar(cpf: str) -> tuple[bool, str]:
    c = limpar(cpf)

    if len(c) != 11:
        return False, "CPF deve ter 11 dígitos"

    if len(set(c)) == 1:
        return False, "CPF inválido (todos os dígitos iguais)"

    # Primeiro dígito verificador
    soma = sum(int(c[i]) * (10 - i) for i in range(9))
    resto = (soma * 10) % 11
    d1 = 0 if resto >= 10 else resto

    if d1 != int(c[9]):
        return False, "Dígito verificador inválido"

    # Segundo dígito verificador
    soma = sum(int(c[i]) * (11 - i) for i in range(10))
    resto = (soma * 10) % 11
    d2 = 0 if resto >= 10 else resto

    if d2 != int(c[10]):
        return False, "Dígito verificador inválido"

    return True, "CPF válido"
