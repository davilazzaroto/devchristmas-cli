"""Apresentação da DevChristmas CLI no terminal."""

from time import sleep

from rich.align import Align
from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

console = Console()
DOURADO = "bold yellow"
VERMELHO = "bold bright_red"
VERDE = "bold bright_green"


def montar_arvore():
    """Colore os enfeites sem alterar o alinhamento dos galhos."""
    linhas = [
        "*",
        "/^\\",
        "/o**\\",
        "/__@__\\",
        "/o^*^\\",
        "/**@**o\\",
        "/___o___\\",
        "/@**o**\\",
        "/**o***@*\\",
        "/_________\\",
        "|||",
    ]
    cores = {"*": "white", "o": DOURADO, "@": VERMELHO, "|": DOURADO}
    arvore = Text(justify="center")
    for indice, linha in enumerate(linhas):
        if indice:
            arvore.append("\n")
        for letra in linha:
            estilo = cores.get(letra, VERDE) if indice else DOURADO
            arvore.append(letra, estilo)
    return arvore


def mostrar_menu():
    if console.is_terminal:
        console.clear()

    menu = Text()
    for numero, rotulo in [
        ("1", "Abrir presente misterioso"),
        ("2", "Curiosidade de programação"),
        ("0", "Encerrar"),
    ]:
        if menu:
            menu.append("\n")
        menu.append(f"[{numero}] ", VERMELHO if numero == "0" else DOURADO)
        menu.append(rotulo, "white")

    boas_vindas = "Feliz Natal, dev! Que seu build passe de primeira!"
    corpo = Group(
        montar_arvore(),
        Align.center(Text("DevChristmas CLI", DOURADO)),
        Align.center(Text(boas_vindas)),
        Text(""),
        Align.center(menu),
    )
    console.print(Panel(corpo, width=56, border_style=VERDE))


def ler_opcao():
    while True:
        opcao = console.input("[bold yellow]> Sua escolha: [/]").strip()
        if opcao in ("1", "2", "0"):
            return opcao
        console.print("Opção inválida. Digite 1, 2 ou 0.", style=VERMELHO)


def animar_presente():
    """Levanta a tampa em três quadros nos terminais interativos."""
    if not console.is_terminal:
        return

    with Live(console=console, auto_refresh=False, transient=True) as cena:
        for altura in range(3):
            quadro = Text("\n" * (2 - altura))
            quadro.append("     >o<\n  +=======+\n", DOURADO)
            quadro.append("   * + * \n" * altura, "white")
            quadro.append("  |   |   |\n  +---+---+", VERMELHO)
            cena.update(quadro, refresh=True)
            sleep(0.3)


def mostrar_conteudo(titulo, mensagem):
    console.print(
        Panel(
            Text(mensagem),
            title=Text(titulo, DOURADO),
            width=56,
            border_style=VERMELHO,
        )
    )
    console.input("[green]Pressione Enter para voltar ao menu...[/]")


def despedir():
    mensagem = "\n* Feliz Natal, dev! Até o próximo commit! *"
    console.print(mensagem, style=DOURADO)
