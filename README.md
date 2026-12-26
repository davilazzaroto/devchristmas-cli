# 🎄 DevChristmas CLI

![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB)
![Rich](https://img.shields.io/badge/Rich-15.0.0-176B42)

Um intervalo natalino no terminal para quem programa. Feito por diversão no dia de Natal com Python 3.13 e Rich, que dá cor à árvore, desenha os painéis e anima a abertura dos presentes.

## O que tem debaixo da árvore?

- **[1] Abrir presente misterioso** — desembrulhe uma das 15 dicas, boas práticas e mensagens para devs.
- **[2] Curiosidade de programação** — descubra uma das 20 curiosidades sobre linguagens, ferramentas e computação.
- **[0] Encerrar** — receba uma despedida natalina.

Pressione **Enter** depois de cada sorteio para voltar ao menu. Durante a sessão, cada categoria evita repetir o último resultado, mesmo que você alterne entre as opções.

## Instalação e execução

Com o Python 3.13 instalado, abra a pasta do projeto no terminal. Crie um ambiente virtual e instale o Rich, a única dependência direta.

### Windows · PowerShell

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

### Windows · Git Bash

```bash
py -3.13 -m venv .venv
./.venv/Scripts/python.exe -m pip install -r requirements.txt
./.venv/Scripts/python.exe main.py
```

Nas próximas vezes, basta executar a última linha. Para sair a qualquer momento, pressione **Ctrl+C**.

## Prévia do terminal

```text
┌──────────────────────────────────────────────────────┐
│                          *                           │
│                         /^\                          │
│                        /o**\                         │
│                       /__@__\                        │
│                        /o^*^\                        │
│                       /**@**o\                       │
│                      /___o___\                       │
│                       /@**o**\                       │
│                      /**o***@*\                      │
│                     /_________\                      │
│                         |||                          │
│                   DevChristmas CLI                   │
│  Feliz Natal, dev! Que seu build passe de primeira!  │
│                                                      │
│            [1] Abrir presente misterioso             │
│            [2] Curiosidade de programação            │
│            [0] Encerrar                              │
└──────────────────────────────────────────────────────┘
> Sua escolha: 
```

## Estrutura do projeto

```text
devchristmas/
├── src/
│   ├── __init__.py
│   ├── interface.py    # Árvore, menu, painéis e animação
│   ├── interacoes.py   # Sorteios e execução das opções
│   └── conteudos.py    # Presentes e curiosidades
├── main.py             # Inicialização e fluxo principal
├── requirements.txt
├── .gitignore
└── README.md
```
