# 🤖 Automação de Preenchimento Web com Python

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0%2B-yellow?style=for-the-badge&logo=pandas)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-0.9%2B-red?style=for-the-badge)

> Um script de automação para ler dados de uma planilha e inseri-los sequencialmente em um formulário web, eliminando a necessidade de digitação manual e repetitiva.

---

## 📝 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [✨ Principais Funcionalidades](#-principais-funcionalidades)
- [🛠️ Tecnologias Utilizadas](#️-tecnologias-utilizadas)

## 📖 Sobre o Projeto

Este projeto foi desenvolvido para automatizar o processo de transferência de informações de uma tabela (Excel/CSV) para um sistema web. A automação simula ações humanas como cliques e digitação para preencher campos de formulário, linha por linha, de forma rápida e precisa.

O objetivo principal é otimizar o tempo e reduzir erros humanos em tarefas de cadastro ou atualização de dados em massa.

## ✨ Principais Funcionalidades

-   **Leitura de Dados:** Utiliza a biblioteca `Pandas` para ler e processar dados de arquivos `.xlsx` ou `.csv`.
-   **Automação de GUI:** Controla o mouse e o teclado com `PyAutoGUI` para navegar e interagir com qualquer site ou sistema desktop.
-   **Pausas Inteligentes:** Usa a biblioteca `time` para gerenciar pausas estratégicas, garantindo que a página web carregue completamente antes de cada ação.
-   **Loop de Execução:** Itera sobre cada linha da planilha, repetindo o processo de preenchimento até a conclusão dos dados.

## 🛠️ Tecnologias Utilizadas

-   **[Python](https://www.python.org/)**: Linguagem de programação base.
-   **[Pandas](https://pandas.pydata.org/)**: Para leitura e manipulação eficiente dos dados da planilha.
-   **[PyAutoGUI](https://pyautogui.readthedocs.io/en/latest/)**: Para automação da interface gráfica do usuário (GUI).
-   **[Time](https://docs.python.org/3/library/time.html)**: Para controle de pausas e esperas.

Feito com ❤️ por Enrico Puttini
