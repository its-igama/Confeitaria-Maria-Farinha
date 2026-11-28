from decimal import Decimal

from .modelos import Categoria, Produto


def carregar(repositorio):
    itens = [
        Produto(1, "Brigadeiro gourmet", Categoria.DOCINHOS, Decimal("3.50"),
                alergenicos=("leite",), sob_encomenda=True, antecedencia_dias=2),
        Produto(2, "Pão de mel recheado", Categoria.DOCINHOS, Decimal("7.50"),
                alergenicos=("glúten", "leite", "ovos"), sob_encomenda=True,
                antecedencia_dias=2),
        Produto(3, "Bolo de cenoura com chocolate", Categoria.BOLOS, Decimal("68.00"),
                unidade="bolo inteiro", alergenicos=("glúten", "leite", "ovos"),
                sob_encomenda=True, antecedencia_dias=3),
        Produto(4, "Torta de limão", Categoria.TORTAS, Decimal("14.00"),
                unidade="fatia", alergenicos=("glúten", "leite", "ovos")),
        Produto(5, "Coxinha de frango", Categoria.SALGADOS, Decimal("2.80"),
                alergenicos=("glúten",), sob_encomenda=True, antecedencia_dias=2),
        Produto(6, "Cappuccino", Categoria.CAFE, Decimal("9.00"),
                alergenicos=("leite",)),
    ]
    for produto in itens:
        repositorio.salvar(produto)
