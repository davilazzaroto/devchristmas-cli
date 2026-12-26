"""Sorteios e interações natalinas."""

from random import choice

from .conteudos import CURIOSIDADES, PRESENTES
from .interface import animar_presente, mostrar_conteudo


def sortear(opcoes, anterior):
    """Exclui o último resultado da categoria antes do sorteio."""
    return choice([item for item in opcoes if item != anterior])


def abrir_presente(anterior):
    animar_presente()
    presente = sortear(PRESENTES, anterior)
    mostrar_conteudo("Seu presente", presente)
    return presente


def mostrar_curiosidade(anterior):
    curiosidade = sortear(CURIOSIDADES, anterior)
    mostrar_conteudo("Você sabia?", curiosidade)
    return curiosidade
