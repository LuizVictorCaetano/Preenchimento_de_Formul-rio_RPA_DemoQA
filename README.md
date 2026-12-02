# Automação de Preenchimento de Formulário (RPA) — DemoQA

Projeto de automação web (RPA) desenvolvido em Python que lê registros de uma planilha Excel (`.xlsx`) e preenche automaticamente o formulário de cadastro **Automation Practice Form** do [DemoQA](https://demoqa.com/automation-practice-form).

## Funcionalidades

- Leitura automatizada de dados cadastrais a partir de planilha Excel (`openpyxl` / `pandas`).
- Preenchimento de campos de texto, seleção de botões de opção (*Gender*) e caixas de seleção (*Hobbies*).
- Manipulação de campos dinâmicos e componentes **React Select** (*Date of Birth*, *Subjects* com autocomplete, *State* e *City*).
- Execução visual no navegador Chromium para acompanhamento do fluxo em tempo real.

## Tecnologias Utilizadas

- **Python 3.13**
- **Playwright** (automação de navegador)
- **openpyxl** (leitura de arquivos `.xlsx`)
- **pandas** (manipulação de dados tabulares)

## Estrutura do Projeto

```text
Projeto_RPA_Formulario_Preencher/
├── data/
│   └── input/
│       └── cadastros.xlsx    # Planilha com os dados de entrada
├── main.py                   # Script principal da automação
├── .gitignore
└── README.md
```
