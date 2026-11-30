"""Regras de desconto (padrão Strategy).

Cada regra sabe calcular o total de um pedido. Quem usa as regras
(o serviço) não precisa saber qual delas está em jogo.
"""
from abc import ABC, abstractmethod
from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")


def _arredondar(valor: Decimal) -> Decimal:
    return valor.quantize(CENTAVO, rounding=ROUND_HALF_UP)


class RegraDesconto(ABC):
    @abstractmethod
    def total(self, preco_unitario: Decimal, quantidade: int) -> Decimal:
        """Total do pedido, já com o desconto aplicado."""


class SemDesconto(RegraDesconto):
    def total(self, preco_unitario, quantidade):
        return _arredondar(preco_unitario * quantidade)


class DescontoPercentual(RegraDesconto):
    """Promoção fixa, tipo 'Semana do Chocolate: 15% off'."""

    def __init__(self, percentual):
        percentual = Decimal(str(percentual))
        if not (0 <= percentual <= 100):
            raise ValueError("O percentual deve estar entre 0 e 100.")
        self.percentual = percentual

    def total(self, preco_unitario, quantidade):
        bruto = preco_unitario * quantidade
        return _arredondar(bruto * (100 - self.percentual) / 100)


class DescontoPorQuantidade(RegraDesconto):
    """Desconto de encomenda grande: a partir de N unidades, X% off."""

    def __init__(self, quantidade_minima, percentual):
        if quantidade_minima < 1:
            raise ValueError("A quantidade mínima deve ser pelo menos 1.")
        self.quantidade_minima = quantidade_minima
        self._desconto = DescontoPercentual(percentual)

    def total(self, preco_unitario, quantidade):
        if quantidade >= self.quantidade_minima:
            return self._desconto.total(preco_unitario, quantidade)
        return SemDesconto().total(preco_unitario, quantidade)


# Regra da casa da Maria Farinha: encomenda grande (50 ou mais) ganha 10%.
QUANTIDADE_MINIMA_DA_CASA = 50
PERCENTUAL_DA_CASA = 10


def criar_regra(tipo, percentual=PERCENTUAL_DA_CASA,
                quantidade_minima=QUANTIDADE_MINIMA_DA_CASA):
    """Escolhe a regra de desconto pelo nome ('nenhum', 'percentual', 'quantidade').

    Fica aqui, e não na CLI, para a camada de apresentação não conter
    regra de negócio: ela só repassa o que o usuário pediu.
    """
    if tipo == "nenhum":
        return SemDesconto()
    if tipo == "percentual":
        return DescontoPercentual(percentual)
    if tipo == "quantidade":
        return DescontoPorQuantidade(quantidade_minima, percentual)
    raise ValueError(f"Tipo de desconto desconhecido: {tipo}.")
