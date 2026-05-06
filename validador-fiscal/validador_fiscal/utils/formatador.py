"""
Formatação dos resultados no terminal (tabela, JSON ou CSV inline).
"""

import json


def exibir(resultado: dict, formato: str = "tabela"):
    if formato == "json":
        print(json.dumps(resultado, indent=2, ensure_ascii=False))
    elif formato == "csv":
        _exibir_csv(resultado)
    else:
        _exibir_tabela(resultado)


def exibir_resumo(resultados: list[dict]):
    total   = len(resultados)
    validos = sum(1 for r in resultados if r.get("valido"))
    invalidos = total - validos

    print("\n" + "=" * 55)
    print(f"  Total processado : {total}")
    print(f"  ✅ Válidos        : {validos}")
    print(f"  ❌ Inválidos      : {invalidos}")
    print("=" * 55 + "\n")


def _exibir_tabela(r: dict):
    icone = "✅" if r.get("valido") else "❌"
    print("\n" + "─" * 55)
    print(f"  {icone}  {r.get('formatado', r.get('original', ''))}  [{r.get('tipo', '?')}]")
    print(f"  Situação : {r.get('mensagem', '')}")

    consulta = r.get("consulta")
    if consulta:
        if consulta.get("aviso"):
            print(f"  ℹ️  {consulta['aviso']}")
        elif consulta.get("erro"):
            print(f"  ⚠️  Consulta: {consulta['erro']}")
        else:
            campos = [
                ("Razão Social",   "razao_social"),
                ("Nome Fantasia",  "nome_fantasia"),
                ("Situação RF",    "situacao"),
                ("Abertura",       "data_abertura"),
                ("Município/UF",   None),
                ("CNAE",          "cnae_principal"),
                ("Telefone",       "telefone"),
                ("E-mail",         "email"),
            ]
            print()
            for label, chave in campos:
                if chave == "municipio_uf":
                    continue
                if chave is None:
                    mun = consulta.get("municipio", "")
                    uf  = consulta.get("uf", "")
                    val = f"{mun}/{uf}" if mun or uf else ""
                else:
                    val = consulta.get(chave, "")
                if val:
                    print(f"  {label:<14}: {val}")
    print("─" * 55)


def _exibir_csv(r: dict):
    campos = [
        r.get("original", ""),
        r.get("formatado", ""),
        r.get("tipo", ""),
        "sim" if r.get("valido") else "nao",
        r.get("mensagem", ""),
    ]
    consulta = r.get("consulta", {})
    if consulta and not consulta.get("erro") and not consulta.get("aviso"):
        campos += [
            consulta.get("razao_social", ""),
            consulta.get("situacao", ""),
            consulta.get("municipio", ""),
            consulta.get("uf", ""),
        ]
    print(";".join(str(c) for c in campos))
