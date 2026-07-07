"""
Detecta se a entrada é CNPJ ou CPF e valida.
"""

import re
from validador_fiscal.validators import cnpj as v_cnpj
from validador_fiscal.validators import cpf as v_cpf


def detectar_tipo(valor: str) -> str:
    digitos = re.sub(r"\D", "", valor)
    if len(digitos) == 14:
        return "CNPJ"
    if len(digitos) == 11:
        return "CPF"
    return "desconhecido"


def validar(valor: str) -> dict:
    tipo = detectar_tipo(valor)
    digitos = re.sub(r"\D", "", valor)

    if tipo == "CNPJ":
        ok, msg = v_cnpj.validar(valor)
        formatado = v_cnpj.formatar(valor)
    elif tipo == "CPF":
        ok, msg = v_cpf.validar(valor)
        formatado = v_cpf.formatar(valor)
    else:
        ok, msg = False, f"Tamanho inválido ({len(digitos)} dígitos)"
        formatado = valor

    return {
        "original":  valor,
        "formatado": formatado,
        "tipo":      tipo,
        "valido":    ok,
        "mensagem":  msg,
    }
