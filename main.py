"""Ponto de entrada do Lab 4 — Polimorfismo + Arena + Boss."""

from racas import Guerreiro, Mago
from arena import Arena
from boss import Boss
from rich.console import Console

console = Console()


def main():
    console.rule("[bold red]⚔  FORJA DE HERÓIS — ARENA  ⚔[/bold red]")


    guerreiro = Guerreiro("Arador")
    mago = Mago("Elara")
    boss = Boss("Ancião Sombrio")
    arena = Arena([guerreiro, mago, boss])
    arena.batalhar(rodadas=5)
    arena.relatorio_rich()


if __name__ == "__main__":
    main()