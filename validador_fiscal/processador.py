"""
Orquestrador principal: valida, consulta e exibe resultados.
"""

from pathlib import Path
from validador_fiscal.validators.detector import validar
from validador_fiscal.consulta.receita import consultar
from validador_fiscal.utils.leitor import ler_arquivo
from validador_fiscal.utils.formatador import exibir, exibir_resumo
from validador_fiscal.exporters.csv_exporter import exportar_csv


class Processador:
    def __init__(self, entrada, arquivo, consulta, saida, formato, silencioso):
        self.entrada   = entrada
        self.arquivo   = arquivo
        self.consultar = consulta
        self.saida     = saida
        self.formato   = formato
        self.silencioso = silencioso

    def _log(self, msg):
        if not self.silencioso:
            print(msg)

    def _processar_um(self, valor: str) -> dict:
        resultado = validar(valor)

        if self.consultar and resultado["valido"]:
            self._log(f"  🔍 Consultando Receita Federal...")
            resultado["consulta"] = consultar(resultado["tipo"], valor)

        return resultado

    def executar(self):
        valores = []

        if self.entrada:
            valores.append(self.entrada.strip())

        if self.arquivo:
            lidos = ler_arquivo(self.arquivo)
            self._log(f"\n📂 {len(lidos)} registro(s) encontrado(s) em {self.arquivo.name}\n")
            valores.extend(lidos)

        if not valores:
            print("Nenhum CNPJ/CPF para processar.")
            return

        resultados = []
        for valor in valores:
            resultado = self._processar_um(valor)
            resultados.append(resultado)
            if not self.silencioso or self.formato != "tabela":
                exibir(resultado, self.formato)

        if len(resultados) > 1:
            exibir_resumo(resultados)

        if self.saida:
            exportar_csv(resultados, self.saida)
            self._log(f"  💾 Resultado salvo em: {self.saida}")
