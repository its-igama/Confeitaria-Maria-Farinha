from decimal import Decimal

import pytest

from catalogo.dados_exemplo import carregar
from catalogo.descontos import DescontoPorQuantidade
from catalogo.modelos import Categoria
from catalogo.repositorio import RepositorioMemoria
from catalogo.servico import CatalogoService, ProdutoNaoEncontrado


@pytest.fixture
def servico():
    repo = RepositorioMemoria()
    carregar(repo)
    return CatalogoService(repo)


def test_cadastrar_gera_proximo_id(servico):
    novo = servico.cadastrar("Cheesecake de goiabada", Categoria.TORTAS, "16.50",
                             unidade="fatia")
    assert novo.id == 7
    assert novo.preco == Decimal("16.50")


def test_busca_ignora_acento_e_maiusculas(servico):
    nomes = [p.nome for p in servico.buscar("PAO de mel")]
    assert nomes == ["Pão de mel recheado"]


def test_filtro_por_categoria(servico):
    docinhos = servico.listar_ativos(Categoria.DOCINHOS)
    assert {p.id for p in docinhos} == {1, 2}


def test_produto_desativado_some_da_vitrine(servico):
    servico.desativar(4)
    assert all(p.id != 4 for p in servico.listar_ativos())


def test_orcamento_de_cem_brigadeiros_com_desconto_da_casa(servico):
    total = servico.orcamento(1, 100, DescontoPorQuantidade(50, 10))
    assert total == Decimal("315.00")


def test_orcamento_de_produto_inexistente_levanta_erro(servico):
    with pytest.raises(ProdutoNaoEncontrado):
        servico.orcamento(99, 2)


def test_preco_zero_nao_e_aceito(servico):
    with pytest.raises(ValueError):
        servico.cadastrar("Bolo de teste", Categoria.BOLOS, "0")


def test_atualizar_preco_muda_o_valor_do_orcamento(servico):
    servico.atualizar_preco(1, "4.00")
    assert servico.orcamento(1, 10) == Decimal("40.00")


def test_atualizar_preco_para_zero_e_rejeitado(servico):
    with pytest.raises(ValueError):
        servico.atualizar_preco(1, "0")
