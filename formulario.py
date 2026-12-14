from playwright.sync_api import Page, expect

from locators import (
    BOTAO_ENVIAR,
    CAMPO_EMAIL,
    CAMPO_NOME,
    CAMPO_SENHA,
    CONFIRMACAO_ENVIO,
    LINK_NOVA_RESPOSTA,
    SECAO_ESTADO,
)


class Formulario:
    def __init__(self, pagina: Page, senha: str) -> None:
        self._senha = senha
        self._campo_senha = pagina.locator(CAMPO_SENHA)
        self._campo_email = pagina.locator(CAMPO_EMAIL)
        self._campo_nome = pagina.locator(CAMPO_NOME)
        self._secao_estado = pagina.locator(SECAO_ESTADO)
        self._botao_enviar = pagina.locator(BOTAO_ENVIAR)
        self._confirmacao = pagina.get_by_text(CONFIRMACAO_ENVIO, exact=True)
        self._nova_resposta = pagina.get_by_role("link", name=LINK_NOVA_RESPOSTA, exact=True)

    def enviar(self) -> None:
        self._botao_enviar.click()
        self._confirmacao.wait_for(state="visible")

    def abrir_nova_resposta(self) -> None:
        self._nova_resposta.click()
        self._campo_email.wait_for(state="visible")

    def preencher_contato(self, email: str, nome: str, estado: str) -> None:
        self._campo_email.fill(email)
        self._campo_senha.fill(self._senha)
        self._campo_nome.fill(nome)
        self._selecionar_estado(estado)

    def _selecionar_estado(self, estado: str) -> None:
        sigla = estado.strip().upper()
        caixa_estado = self._secao_estado.get_by_role("checkbox", name=sigla, exact=True)
        # O Google Forms usa uma div com role="checkbox" e atualiza aria-checked.
        for tentativa in range(1, 4):
            if caixa_estado.is_checked():
                return
            caixa_estado.press("Space")
            try:
                expect(caixa_estado).to_be_checked(timeout=1000)
                return
            except AssertionError:
                if tentativa == 3:
                    raise
