from dataclasses import dataclass
from decimal import Decimal
from enum import Enum


class Categoria(Enum):
    BOLOS = "Bolos"
    TORTAS = "Tortas"
    DOCINHOS = "Docinhos"
    SALGADOS = "Salgados"
    CAFE = "Café e bebidas"


@dataclass(frozen=True)
class Produto:
    id: int
    nome: str
    categoria: Categoria
    preco: Decimal                      # preço de UMA unidade de venda
    unidade: str = "unidade"            # "unidade", "fatia", "bolo inteiro"...
    alergenicos: tuple = ()             # ex.: ("leite", "ovos", "glúten")
    sob_encomenda: bool = False
    antecedencia_dias: int = 0          # só faz sentido se for sob encomenda
    ativo: bool = True

    def __post_init__(self):
        if not self.nome.strip():
            raise ValueError("O produto precisa de um nome.")
        if self.preco <= 0:
            raise ValueError("O preço precisa ser maior que zero.")
        if self.antecedencia_dias < 0:
            raise ValueError("A antecedência não pode ser negativa.")
