from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from configuracoes import Configuracoes
from formulario import Formulario
from navegador import Navegador
from planilha import Planilha

ARQUIVO_CONTATOS = Path(__file__).resolve().with_name("RPA.xlsx")



def conferir_contatos(formulario: Formulario, planilha: Planilha) -> None:
    for numero, (email, nome, estado) in enumerate(planilha.obter_contatos(), start=1):
        if numero > 1:
            formulario.abrir_nova_resposta()

        formulario.preencher_contato(email, nome, estado)

        input(f"Registro {numero}: confira os campos e pressione Enter para enviar...")
        try:
            formulario.enviar()
        except PlaywrightTimeoutError:
            print(f"Envio do registro {numero} não confirmado. Confira as respostas antes de reenviar.")
            return

        try:
            planilha.registrar_confirmacao(numero, email, nome, estado)
        except Exception:
            print(f"Registro {numero} confirmado pelo Google, mas houve erro ao salvar. Não reenvie.")
            raise
        print(f"Registro {numero} confirmado e salvo em {planilha.arquivo_saida.name}.")


def main() -> None:
    planilha = Planilha(ARQUIVO_CONTATOS)
    print(f"Total de registros: {planilha.quantidade_registros}")
    if planilha.quantidade_registros == 0:
        return

    config = Configuracoes()
    with Navegador().acessar(config.url_formulario) as pagina:
        formulario = Formulario(pagina, config.senha)
        conferir_contatos(formulario, planilha)


if __name__ == "__main__":
    main()
