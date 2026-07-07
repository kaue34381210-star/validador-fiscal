# 🔍 Validador Fiscal CLI

> Valide CNPJ e CPF via terminal — verificação de dígitos, consulta à Receita Federal e processamento em lote.

CLI em Python para validar CNPJ e CPF individualmente ou em lote, com consulta automática de dados cadastrais na Receita Federal via BrasilAPI.

---

## ✨ Funcionalidades

- ✅ Validação de CNPJ por cálculo de dígitos verificadores
- ✅ Validação de CPF por cálculo de dígitos verificadores
- ✅ Detecção automática do tipo (CNPJ ou CPF)
- ✅ Consulta de dados na Receita Federal (razão social, situação, CNAE, endereço)
- ✅ Processamento em lote via arquivo `.txt` ou `.csv`
- ✅ Exportação dos resultados para CSV
- ✅ Saída em tabela, JSON ou CSV no terminal

## 🚀 Instalação

```bash
git clone https://github.com/seu-usuario/validador-fiscal.git
cd validador-fiscal
```

Sem dependências externas — usa apenas a biblioteca padrão do Python 3.8+.

## 💻 Uso

### Validar um único CNPJ ou CPF

```bash
python main.py 11.222.333/0001-81
python main.py 111.444.777-35
```

### Com consulta à Receita Federal

```bash
python main.py 60.701.190/0001-04 --consulta
```

### Processar um arquivo em lote

```bash
python main.py --arquivo exemplos/lista.txt
python main.py --arquivo lista.csv --consulta --saida resultado.csv
```

### Formatos de saída

```bash
python main.py 11.222.333/0001-81 --formato json
python main.py --arquivo lista.txt --formato csv
```

## 📋 Parâmetros

| Parâmetro | Descrição | Padrão |
|---|---|---|
| `entrada` | CNPJ ou CPF para validar | — |
| `--arquivo` | Arquivo `.txt` ou `.csv` com lista | — |
| `--consulta` | Consulta dados na Receita Federal | desativado |
| `--saida` | Salva resultado em CSV | — |
| `--formato` | `tabela`, `json` ou `csv` | `tabela` |
| `--silencioso` | Suprime progresso | — |

## 📌 Exemplos de saída

```
───────────────────────────────────────────────────────
  ✅  60.701.190/0001-04  [CNPJ]
  Situação : CNPJ válido

  Razão Social  : ITAU UNIBANCO HOLDING S.A.
  Situação RF   : ATIVA
  Abertura      : 1943-01-02
  Município/UF  : SAO PAULO/SP
  CNAE          : Bancos múltiplos, com carteira comercial
───────────────────────────────────────────────────────
```

## 📂 Formato do arquivo em lote (.txt)

```
# Comentários são ignorados
11.222.333/0001-81
111.444.777-35
60701190000104
```

## 🗂️ Estrutura do projeto

```
validador-fiscal/
├── main.py
├── validador_fiscal/
│   ├── processador.py
│   ├── validators/
│   │   ├── cnpj.py
│   │   ├── cpf.py
│   │   └── detector.py
│   ├── consulta/
│   │   └── receita.py
│   ├── exporters/
│   │   └── csv_exporter.py
│   └── utils/
│       ├── leitor.py
│       └── formatador.py
├── exemplos/
│   └── lista.txt
└── tests/
    └── test_validador.py
```

## 🧪 Testes

```bash
python tests/test_validador.py
```

## ⚠️ Observações

- A consulta de CNPJ usa a [BrasilAPI](https://brasilapi.com.br) (gratuita, sem autenticação)
- A consulta de CPF não está disponível via API pública — a Receita Federal exige autenticação gov.br
- Respeite os limites de requisições da BrasilAPI ao processar grandes lotes

## 📄 Licença

MIT License

---

*Desenvolvido com assistência de [Claude](https://claude.ai) (Anthropic)*
