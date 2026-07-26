
from dado import rolar_todos_atributos


class Personagem:
    """Representa um herói com 6 atributos numéricos (estilo D&D 5e)."""

    def __init__(self, nome: str, rolar: bool = True):
        """Inicializa o personagem; se rolar=True gera atributos aleatórios."""
        self.nome = nome

        

        if rolar:

            atributos=rolar_todos_atributos()
            

            self.forca = atributos["FOR"]
            self.destreza = atributos["DES"]
            self.constituicao = atributos["CON"]
            self.sabedoria = atributos["SAB"]
            self.inteligencia = atributos["INT"]
            self.carisma = atributos["CAR"]
            self.pontos_de_vida=50
        else:
            self.forca = 0
            self.destreza = 0
            self.constituicao = 0
            self.sabedoria = 0
            self.inteligencia = 0
            self.carisma = 0
            self.pontos_de_vida=50

    def nivel_total(self) -> int:
        """Retorna a soma dos 6 atributos."""

        return (
            self.forca + self.destreza + self.constituicao
            + self.sabedoria + self.inteligencia + self.carisma
        )

    def esta_vivo(self) -> bool:
        return self.pontos_de_vida > 0

    def receber_dano(self, dano: int) -> None:
        self.pontos_de_vida = max(0, self.pontos_de_vida - dano)

    def atacar(self, alvo: "Personagem") -> int:
        raise NotImplementedError(
            f"{type(self).__name__} deve implementar atacar()."
        )
    
    def __str__(self) -> str:
        return f"{self.nome} (nível: {self.nivel_total()})"

    def __repr__(self) -> str:
        return f"Personagem('{self.nome}', rolar=False)"

    def __eq__(self, other) -> bool:
        if self.nivel_total()==other.nivel_total():
            return True
        else:
            return False

    def __lt__(self, other) -> bool:
        return self.nivel_total() < other.nivel_total()

    def exibir_ficha_rich(self) -> None:
        from rich.console import Console
        from rich.table import Table
        console = Console()
        tabela = Table(title=f"Ficha de {self.nome}")
        tabela.add_column("Atributo"); tabela.add_column("Valor", justify="right")
        for attr in ["forca","destreza","constituicao","sabedoria","inteligencia","carisma"]:
            tabela.add_row(attr.capitalize(), str(getattr(self, attr, 0)))
        console.print(tabela)

       
       