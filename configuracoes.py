from pathlib import Path


class Configuracoes:
    def __init__(self) -> None:
        arquivo = Path(__file__).resolve().with_name(".env")
        dados = {}
        for linha in arquivo.read_text(encoding="utf-8-sig").splitlines():
            chave, separador, valor = linha.partition("=")
            if separador:
                dados[chave.strip()] = valor.strip()
        self.senha = dados.get("SENHA")
        self.url_formulario = dados.get("URL_FORMULARIO")
        if not self.senha or not self.url_formulario:
            raise ValueError("Defina SENHA e URL_FORMULARIO no arquivo .env.")
