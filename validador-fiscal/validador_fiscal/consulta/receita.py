"""
Consulta de dados de CNPJ e CPF via APIs públicas.

CNPJ: BrasilAPI (https://brasilapi.com.br/api/cnpj/v1/{cnpj})
CPF:  Não há API pública oficial — retorna aviso informativo.
"""

import urllib.request
import urllib.error
import json
import re
import time


BRASILAPI_CNPJ = "https://brasilapi.com.br/api/cnpj/v1/{}"
TIMEOUT = 10


def _get(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "validador-fiscal-cli/1.0"},
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def consultar_cnpj(cnpj: str) -> dict:
    digitos = re.sub(r"\D", "", cnpj)
    url = BRASILAPI_CNPJ.format(digitos)

    try:
        data = _get(url)
        return {
            "fonte":             "BrasilAPI / Receita Federal",
            "razao_social":      data.get("razao_social", ""),
            "nome_fantasia":     data.get("nome_fantasia", ""),
            "situacao":          data.get("descricao_situacao_cadastral", ""),
            "data_situacao":     data.get("data_situacao_cadastral", ""),
            "data_abertura":     data.get("data_inicio_atividade", ""),
            "natureza_juridica": data.get("natureza_juridica", ""),
            "porte":             data.get("porte", ""),
            "capital_social":    data.get("capital_social", ""),
            "logradouro":        data.get("logradouro", ""),
            "numero":            data.get("numero", ""),
            "complemento":       data.get("complemento", ""),
            "bairro":            data.get("bairro", ""),
            "municipio":         data.get("municipio", ""),
            "uf":                data.get("uf", ""),
            "cep":               data.get("cep", ""),
            "telefone":          data.get("ddd_telefone_1", ""),
            "email":             data.get("email", ""),
            "cnae_principal":    (
                data.get("cnae_fiscal_descricao", "") or
                str(data.get("cnae_fiscal", ""))
            ),
            "erro": None,
        }

    except urllib.error.HTTPError as e:
        if e.code == 404:
            return {"erro": "CNPJ não encontrado na Receita Federal"}
        if e.code == 429:
            return {"erro": "Limite de requisições atingido. Tente novamente em alguns segundos."}
        return {"erro": f"Erro HTTP {e.code}: {e.reason}"}

    except urllib.error.URLError as e:
        return {"erro": f"Sem conexão com a internet: {e.reason}"}

    except Exception as e:
        return {"erro": f"Erro inesperado: {e}"}


def consultar_cpf(cpf: str) -> dict:
    """
    Não existe API pública oficial para consulta de CPF.
    A Receita Federal exige autenticação gov.br para acesso aos dados.
    """
    return {
        "erro": None,
        "aviso": (
            "Consulta de CPF não disponível via API pública.\n"
            "         A Receita Federal requer autenticação gov.br.\n"
            "         Acesse: https://www.gov.br/receitafederal/pt-br/servicos/situacao-fiscal"
        ),
    }


def consultar(tipo: str, valor: str) -> dict:
    if tipo == "CNPJ":
        return consultar_cnpj(valor)
    if tipo == "CPF":
        return consultar_cpf(valor)
    return {"erro": "Tipo desconhecido para consulta"}
