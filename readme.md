# Akairo – Ferramenta para organização e manipulação de arquivos

O Akairo é uma ferramenta simples e prática para quem lida com muitos arquivos no dia a dia. Ele oferece duas interfaces:
• **CLI** para uso rápido no terminal
• **GUI** construída em Tkinter para quem prefere algo visual

O objetivo é agilizar tarefas repetitivas como renomear lotes de arquivos, converter imagens e organizar PDFs automaticamente.

---

## ✨ Funcionalidades

### ✔ Renomear arquivos em massa

Adiciona um prefixo e renomeia todos os arquivos de um diretório seguindo uma ordem numérica.

### ✔ Converter imagens

Transforma arquivos JPG, PNG, JPEG, BMP ou GIF para outro formato escolhido.

### ✔ Organizar PDFs

Cria automaticamente subpastas com base na primeira letra do nome de cada PDF e move os arquivos para os diretórios correspondentes.

### ✔ Interface gráfica (GUI)

Uma janela simples e funcional com barra de progresso, ideal para quem prefere não usar terminal.

---

## 📂 Estrutura do projeto

```
CLI-PROJECT/
│
├── akairo_cli/
│   ├── __pycache__/       # Cache automático do Python
│   ├── cli.py             # Interface de linha de comando
│   ├── core.py            # Funções principais
│   ├── gui.py             # Interface Tkinter
│   └── main.py            # Ponto de entrada (CLI/GUI)
│         
│
├── pyproject.toml         # Configuração do projeto
└── readme.md              # Documentação principal

```

---

## 🛠 Instalação

Clone o repositório:

```bash
git clone https://github.com/fabiojnrdev/akairo.git
cd akairo
```

Instale o Pillow (necessário para conversão de imagens):

```bash
pip install pillow
```

Tkinter já vem com o Python na maioria das instalações.

---

## 💻 Como usar

---

### ▶ Usando a GUI

Execute:

```bash
python main.py
```

A janela principal será aberta automaticamente.

---

### ▶ Usando a CLI

#### Renomear arquivos:

```bash
python cli.py rename <diretório> <prefixo>
```

#### Converter imagens:

```bash
python cli.py convert <diretório> <formato_alvo>
```

#### Organizar PDFs:

```bash
python cli.py organize <diretório>
```

---

## 🧩 Arquitetura interna

Toda a lógica está no arquivo `core.py`.
A CLI e a GUI apenas chamam essas funções, mantendo o código limpo, reutilizável e fácil de manter.

---

## 🚀 Melhorias futuras

* Geração de `.exe` usando PyInstaller
* Visualização prévia das imagens antes de converter
* Logs detalhados
* Interface mais moderna (customtkinter / PyQt futuramente)
* Tema escuro

---

## 📜 Licença MIT

```
MIT License

Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
