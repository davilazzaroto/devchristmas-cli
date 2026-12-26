"""Ponto de entrada da DevChristmas CLI."""

import sys

from src import interface, interacoes


def executar():
    ultimo_presente = None
    ultima_curiosidade = None

    while True:
        interface.mostrar_menu()
        opcao = interface.ler_opcao()
        if opcao == "0":
            return
        if opcao == "1":
            ultimo_presente = interacoes.abrir_presente(ultimo_presente)
        else:
            ultima_curiosidade = interacoes.mostrar_curiosidade(
                ultima_curiosidade
            )


def main():
    """Encerra com a mesma despedida em caso de Ctrl+C ou fim da entrada."""
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        executar()
    except (KeyboardInterrupt, EOFError):
        pass
    interface.despedir()


if __name__ == "__main__":
    main()
