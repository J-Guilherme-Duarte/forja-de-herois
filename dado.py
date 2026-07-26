"""
Módulo de utilitários para rolagem de dados.

Este módulo é importado por outros módulos do projeto Forja de Heróis.
"""

import random


def rolar_dado(lados: int = 6) -> int:
    """Rola um dado com o número de lados especificado.
    """
    return random.randint(1, lados)


def rolar_atributo() -> int:
    """Rola 4 dados de 6 lados, descarta o menor e soma os 3 maiores."""
    valores = []
    for _ in range(4):
        numero = rolar_dado(6)
        valores.append(numero)

    menor_numero = min(valores)
    valores.remove(menor_numero)

    soma = sum(valores)
    return soma




def rolar_todos_atributos() -> dict:
    """Rola os 6 atributos de um personagem.
    """
    atributos = {}
    for chave in ["FOR", "DES", "CON", "SAB", "INT", "CAR"]:
        atributos[chave] = rolar_atributo()

    return atributos
