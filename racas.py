"""Módulo de raças — subclasses de Personagem com bônus raciais."""
from dado import rolar_dado
from personagem import Personagem


class Guerreiro(Personagem):
    '''Cria um personagem com bonus em forca e constituicao.
    '''
    bonus_racial = {"forca": 2, "constituicao": 1}

    def __init__(self, nome: str, rolar: bool = True):
        super().__init__(nome, rolar)
        self.forca += self.bonus_racial["forca"]
        self.constituicao += self.bonus_racial["constituicao"]

    def atacar(self, alvo: Personagem) -> int:
            dano = rolar_dado(8) + (self.forca - 10) // 2
            print(f"{alvo} recebeu {dano} de dano")
            alvo.receber_dano(dano)
            




class Mago(Personagem):
    '''Cria um personagem com bonus em inteligencia e sabedoria.
    '''
    bonus_racial = {"inteligencia": 2, "sabedoria": 1}

    def __init__(self, nome: str, rolar: bool = True):
        super().__init__(nome, rolar) 

        self.inteligencia += self.bonus_racial["inteligencia"]
        self.sabedoria += self.bonus_racial["sabedoria"]

    def atacar(self, alvo: Personagem) -> int:
            dano = rolar_dado(6)+rolar_dado(6) + (self.inteligencia - 10) // 2
            print(f"{alvo} recebeu {dano} de dano")
            alvo.receber_dano(dano)