from collections.abc import Iterator
from datetime import datetime
from pathlib import Path

import pandas as pd
import xlwt


class Planilha:
    COLUNAS_CONTATOS = ("E-mail", "Qual seu nome", "ESTADO")

    def __init__(self, caminho: Path) -> None:
        self._caminho = Path(caminho)
        self._tabela = self._carregar_planilha()

        # O XLS permite 65.536 linhas, incluindo o cabeçalho.
        if self.quantidade_registros > 65_535:
            raise ValueError("Divida a entrada em lotes de até 65.535 contatos para gerar o XLS.")

        self._preparar_saida()

    def _preparar_saida(self) -> None:
        instante = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        self.arquivo_saida = self._caminho.with_name(f"Conciliacao_{instante}.xls")
        self._livro = xlwt.Workbook()
        self._saida = self._livro.add_sheet("Confirmados")
        colunas = [
            ("Linha Excel", 14),
            ("E-mail", 40),
            ("Nome", 36),
            ("Estado", 12),
            ("Status", 18),
            ("Confirmado em", 24),
        ]
        destaque = xlwt.easyxf("font: bold on")
        for coluna, (titulo, largura) in enumerate(colunas):
            self._saida.write(0, coluna, titulo, destaque)
            self._saida.col(coluna).width = 256 * largura
        self._formato_data = xlwt.easyxf(num_format_str="DD/MM/YYYY HH:MM:SS")

    def _carregar_planilha(self) -> pd.DataFrame:
        if not self._caminho.is_file():
            raise FileNotFoundError(f"Planilha não encontrada: {self._caminho}")

        tabela = pd.read_excel(self._caminho, dtype=str, keep_default_na=False)
        ausentes = [nome for nome in self.COLUNAS_CONTATOS if nome not in tabela.columns]
        if ausentes:
            raise ValueError(f"Colunas ausentes em {self._caminho.name}: {', '.join(ausentes)}")

        return tabela[list(self.COLUNAS_CONTATOS)]

    def obter_contatos(self) -> Iterator[tuple[str, str, str]]:
        return self._tabela.itertuples(index=False, name=None)

    def registrar_confirmacao(self, numero: int, email: str, nome: str, estado: str) -> None:
        dados = (numero + 1, email, nome, estado.strip().upper(), "Confirmado")
        for coluna, valor in enumerate(dados):
            self._saida.write(numero, coluna, valor)
        self._saida.write(numero, len(dados), datetime.now(), self._formato_data)

        # Preserva a última versão completa até a nova gravação terminar.
        temporario = self.arquivo_saida.with_suffix(".tmp.xls")
        self._livro.save(str(temporario))
        temporario.replace(self.arquivo_saida)

    @property
    def quantidade_registros(self) -> int:
        return len(self._tabela)
