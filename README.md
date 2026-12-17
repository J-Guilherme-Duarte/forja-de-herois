![Python](https://img.shields.io/badge/Python-3-blue)
![POO](https://img.shields.io/badge/POO-Project-red)
![CLI](https://img.shields.io/badge/Interface-Rich%20CLI-green)
![Status](https://img.shields.io/badge/status-concluded-brightgreen)

# Forja de Heróis // RPG em Python

Jogo de RPG em texto para terminal desenvolvido em **Python** como projeto da disciplina de **Programação Orientada a Objetos (POO)** no **IFRN**, aplicando conceitos de modelagem orientada a objetos e mecânicas inspiradas em **D&D 5e**.

## Funcionalidades e Mecânicas

- **Geração de Atributos (`dado.py`):** Rolagem estilo D&D 5e (4d6, descartando o menor dado e somando os 3 maiores) para gerar os 6 atributos: `FOR`, `DES`, `CON`, `SAB`, `INT` e `CAR`.
- **Classe Base (`personagem.py`):** Gerenciamento de pontos de vida (PV), cálculo de nível total (soma dos atributos), verificação de estado (`esta_vivo()`), sobrecarga de operadores (`__str__`, `__repr__`, `__eq__`, `__lt__`) e exibição de ficha estilizada em tabela com **Rich**.
- **Raças Jogáveis (`racas.py`):**
  - **Guerreiro:** Bônus racial de `+2` em Força e `+1` em Constituição. Ataque baseado em `1d8 + modificador de FOR`.
  - **Mago:** Bônus racial de `+2` em Inteligência e `+1` em Sabedoria. Ataque baseado em `2d6 + modificador de INT`.
- **Chefe Final (`boss.py`):** Antagonista (*Ancião Sombrio*) com 200 de PV, escudo redutor de dano e ataque especial (`2d10 + modificador de FOR`).
- **Combate em Arena (`arena.py`):** Batalha por turnos em que a `Arena` executa ataques polimorficamente (escolhendo alvos vivos aleatoriamente a cada turno), registra o histórico de eventos e exibe o relatório final em tabela com **Rich** (Personagem, Raça, PV e Status).
- **Execução Padrão (`main.py`):** Simula um combate de **5 rodadas** entre **Arador** (`Guerreiro`), **Elara** (`Mago`) e o **Ancião Sombrio** (`Boss`).

## Requisitos

- **Python 3.x**
- **Rich** (utilizada na exibição da ficha do personagem em tabela no terminal)

## Estrutura do Projeto

```text
forja-de-herois/
├── main.py          # Menu principal e execução do jogo
├── dado.py          # Sistema de rolagem de dados e atributos (RNG)
├── personagem.py    # Classe base Personagem e ficha com Rich
├── racas.py         # Subclasses Guerreiro e Mago com bônus raciais
├── arena.py         # Lógica do sistema de combate
├── boss.py          # Antagonista final (Boss) com escudo
└── README.md
```

## Como Executar o Projeto

1. Clone o repositório:
```bash
git clone https://github.com/J-Guilherme-Duarte/forja-de-herois.git
```

2. Acesse a pasta do projeto:
```bash
cd forja-de-herois
```

3. Instale a dependência necessária:
```bash
pip install rich
```

4. Execute o jogo:
```bash
python main.py
```

## Conceitos Aplicados

- **Programação Orientada a Objetos:** Herança, polimorfismo, encapsulamento e sobrecarga de operadores (`__eq__`, `__lt__`, `__str__`, `__repr__`)
- **Modularização:** Organização do código em múltiplos módulos Python
- **RNG e Lógica de Jogo:** Uso do módulo nativo `random` para rolagem de dados e combate
- **Exibição em CLI:** Formatação de tabelas no terminal com a biblioteca `rich`

## Autores

- **Professor:** Demetrios Araujo Magalhaes Coutinho
- [José Guilherme Duarte da Silva](https://github.com/J-Guilherme-Duarte)
- [João Gabriel Sarmento Fernandes](https://github.com/joaog139)
