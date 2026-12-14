# Automação assistida de formulários com Python

O robô lê contatos no Excel, preenche um Google Forms com Playwright e aguarda a conferência do operador. **Cada Enter no terminal envia uma resposta real.** O robô só registra o contato no relatório XLS depois de encontrar a mensagem “Sua resposta foi registrada.”.

## Conceitos aplicados

Durante o desenvolvimento, apliquei conceitos de **programação orientada a objetos**, **modularização** e **encapsulamento**. Distribuí as responsabilidades entre as classes `Configuracoes`, `Planilha`, `Navegador` e `Formulario`, cada uma em seu próprio módulo. Por exemplo, `Formulario.preencher_contato()` reúne o preenchimento dos campos e a seleção do estado em uma única chamada.

Também apliquei três práticas para tornar a automação mais confiável.

- **Validação de dados** — A classe `Planilha` verifica se o Excel contém as colunas obrigatórias antes de abrir o navegador.
- **Tratamento de exceções** — Se o prazo de confirmação do envio expirar, o robô interrompe o processamento e orienta o operador a conferir as respostas antes de reenviar.
- **Gerenciamento de recursos** — A classe `Navegador` usa `try/finally` para fechar o Chromium mesmo quando ocorre um erro durante o processamento.

## Como executar no Windows

Use Python 3.11 ou superior. No PowerShell, dentro da pasta do projeto, execute os comandos abaixo na primeira configuração.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
Copy-Item .env.example .env
Copy-Item RPA_exemplo.xlsx RPA.xlsx
```

1. Crie um formulário de teste sob seu controle, em português, com e-mail, Senha (resposta curta), Qual seu nome? (parágrafo) e Estado (caixas MG, SP e DF). Habilite o link para outra resposta.
2. Preencha URL_FORMULARIO no arquivo .env com o endereço do formulário. Use o formato CHAVE=valor sem aspas. SENHA é um campo enviado ao formulário. Use somente um valor fictício, nunca uma credencial.
3. Confira os seletores de locators.py. Os XPaths de e-mail e senha dependem da estrutura do formulário e podem precisar de ajustes.
4. Revise RPA.xlsx. Preserve os cabeçalhos E-mail, Qual seu nome e ESTADO.

```powershell
.\.venv\Scripts\python.exe rpa.py
```

## Conciliação

Cada execução com confirmações cria um arquivo Conciliacao_*.xls com a linha de origem, o e-mail, o nome, o estado, o status e a hora local. Mantenha o relatório fechado durante a execução. O limite é de 65.535 contatos por lote.

Se a confirmação demorar demais, o processamento para. Confira as respostas recebidas e remova da próxima entrada os contatos já enviados. A retomada não é automática.

## Organização

- rpa.py coordena a conferência e o envio.
- planilha.py lê os contatos com Pandas e grava o relatório com xlwt.
- navegador.py abre e fecha o Chromium.
- formulario.py e locators.py concentram as interações e os seletores.
- configuracoes.py lê o arquivo local .env.

Projeto de estudo desenvolvido com apoio de inteligência artificial na escrita, revisão e refatoração do código.
