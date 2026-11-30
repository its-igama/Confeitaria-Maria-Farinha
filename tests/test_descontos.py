from decimal import Decimal

import pytest

from catalogo.descontos import (DescontoPercentual, DescontoPorQuantidade,
                                SemDesconto, criar_regra)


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


def test_criar_regra_escolhe_a_classe_certa():
    assert isinstance(criar_regra("nenhum"), SemDesconto)
    assert isinstance(criar_regra("percentual", 15), DescontoPercentual)
    assert isinstance(criar_regra("quantidade"), DescontoPorQuantidade)


def test_criar_regra_desconhecida_e_rejeitada():
    with pytest.raises(ValueError):
        criar_regra("leve-12-pague-10")
