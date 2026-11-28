from decimal import Decimal

import pytest

from catalogo.descontos import DescontoPercentual, DescontoPorQuantidade, SemDesconto


def test_sem_desconto_multiplica_preco_pela_quantidade():
    assert SemDesconto().total(Decimal("3.50"), 10) == Decimal("35.00")


def test_desconto_percentual_aplica_sobre_o_total():
    # 100 brigadeiros a 3,50 = 350,00; com 15% off sobram 297,50
    assert DescontoPercentual(15).total(Decimal("3.50"), 100) == Decimal("297.50")


def test_desconto_percentual_arredonda_para_centavos():
    # 3 x 2,80 = 8,40; 10% off = 7,56 (sem dízima)
    assert DescontoPercentual(10).total(Decimal("2.80"), 3) == Decimal("7.56")


def test_desconto_por_quantidade_nao_vale_abaixo_do_minimo():
    regra = DescontoPorQuantidade(50, 10)
    assert regra.total(Decimal("3.50"), 49) == Decimal("171.50")


def test_desconto_por_quantidade_vale_a_partir_do_minimo():
    regra = DescontoPorQuantidade(50, 10)
    assert regra.total(Decimal("3.50"), 50) == Decimal("157.50")


@pytest.mark.parametrize("percentual", [-1, 101])
def test_percentual_invalido_e_rejeitado(percentual):
    with pytest.raises(ValueError):
        DescontoPercentual(percentual)
