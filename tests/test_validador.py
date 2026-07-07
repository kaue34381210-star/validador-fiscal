"""
Testes unitários do Validador Fiscal.
"""

import sys
import os
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from validador_fiscal.validators.cnpj import validar as val_cnpj, formatar as fmt_cnpj
from validador_fiscal.validators.cpf import validar as val_cpf, formatar as fmt_cpf
from validador_fiscal.validators.detector import validar, detectar_tipo
from validador_fiscal.utils.leitor import ler_arquivo
from validador_fiscal.exporters.csv_exporter import exportar_csv


# ── CNPJ ─────────────────────────────────────────────────────────────────────

class TestCNPJ:
    def test_cnpj_valido(self):
        ok, _ = val_cnpj("11.222.333/0001-81")
        assert ok

    def test_cnpj_valido_sem_mascara(self):
        ok, _ = val_cnpj("11222333000181")
        assert ok

    def test_cnpj_digito_invalido(self):
        ok, _ = val_cnpj("11.222.333/0001-82")
        assert not ok

    def test_cnpj_todos_zeros(self):
        ok, _ = val_cnpj("00000000000000")
        assert not ok

    def test_cnpj_tamanho_errado(self):
        ok, _ = val_cnpj("1234567")
        assert not ok

    def test_cnpj_formatacao(self):
        assert fmt_cnpj("11222333000181") == "11.222.333/0001-81"

    def test_cnpj_receita_federal(self):
        # CNPJ real da Receita Federal do Brasil
        ok, _ = val_cnpj("00.394.460/0001-41")
        assert ok


# ── CPF ──────────────────────────────────────────────────────────────────────

class TestCPF:
    def test_cpf_valido(self):
        ok, _ = val_cpf("111.444.777-35")
        assert ok

    def test_cpf_valido_sem_mascara(self):
        ok, _ = val_cpf("11144477735")
        assert ok

    def test_cpf_digito_invalido(self):
        ok, _ = val_cpf("111.444.777-36")
        assert not ok

    def test_cpf_todos_iguais(self):
        ok, _ = val_cpf("111.111.111-11")
        assert not ok

    def test_cpf_tamanho_errado(self):
        ok, _ = val_cpf("12345")
        assert not ok

    def test_cpf_formatacao(self):
        assert fmt_cpf("11144477735") == "111.444.777-35"


# ── Detector ─────────────────────────────────────────────────────────────────

class TestDetector:
    def test_detecta_cnpj(self):
        assert detectar_tipo("11.222.333/0001-81") == "CNPJ"

    def test_detecta_cpf(self):
        assert detectar_tipo("111.444.777-35") == "CPF"

    def test_detecta_desconhecido(self):
        assert detectar_tipo("123") == "desconhecido"

    def test_resultado_completo_cnpj(self):
        r = validar("11.222.333/0001-81")
        assert r["tipo"] == "CNPJ"
        assert r["valido"] is True
        assert r["formatado"] == "11.222.333/0001-81"

    def test_resultado_completo_cpf(self):
        r = validar("111.444.777-35")
        assert r["tipo"] == "CPF"
        assert r["valido"] is True

    def test_resultado_invalido(self):
        r = validar("00000000000")
        assert r["valido"] is False


# ── Leitor de arquivo ─────────────────────────────────────────────────────────

class TestLeitor:
    def test_le_txt(self):
        lista = Path(__file__).parent.parent / "exemplos" / "lista.txt"
        valores = ler_arquivo(lista)
        assert len(valores) >= 3

    def test_le_csv(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv",
                                         delete=False, encoding="utf-8") as f:
            f.write("cnpj\n11.222.333/0001-81\n111.444.777-35\n")
            nome = f.name
        valores = ler_arquivo(Path(nome))
        assert len(valores) >= 1


# ── Exportador ───────────────────────────────────────────────────────────────

class TestExportador:
    def test_exporta_csv(self):
        resultados = [
            {"original": "11222333000181", "formatado": "11.222.333/0001-81",
             "tipo": "CNPJ", "valido": True, "mensagem": "CNPJ válido"},
            {"original": "00000000000", "formatado": "000.000.000-00",
             "tipo": "CPF", "valido": False, "mensagem": "CPF inválido"},
        ]
        with tempfile.NamedTemporaryFile(suffix=".csv", delete=False) as f:
            caminho = Path(f.name)
        exportar_csv(resultados, caminho)
        conteudo = caminho.read_text(encoding="utf-8-sig")
        assert "CNPJ" in conteudo
        assert "valido" in conteudo.lower() or "original" in conteudo.lower()


if __name__ == "__main__":
    suites = [TestCNPJ, TestCPF, TestDetector, TestLeitor, TestExportador]
    total = ok = 0
    for suite in suites:
        obj = suite()
        for name in sorted(dir(obj)):
            if name.startswith("test_"):
                total += 1
                try:
                    getattr(obj, name)()
                    print(f"  ✅ {suite.__name__}.{name}")
                    ok += 1
                except Exception as e:
                    print(f"  ❌ {suite.__name__}.{name}: {e}")
    print(f"\n{ok}/{total} testes passaram")
