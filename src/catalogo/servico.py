import unicodedata
from dataclasses import replace
from decimal import Decimal

from .descontos import SemDesconto
from .modelos import Produto


class ProdutoNaoEncontrado(Exception):
    pass


def _normalizar(texto):
    """'Pão de Mel' -> 'pao de mel'. Cliente digita sem acento o tempo todo."""
    decomposto = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in decomposto if unicodedata.category(c) != "Mn")
    return sem_acento.lower().strip()


class CatalogoService:
    def __init__(self, repositorio):
        self.repositorio = repositorio

    def cadastrar(self, nome, categoria, preco, **extras):
        produto = Produto(
            id=self.repositorio.proximo_id(),
            nome=nome,
            categoria=categoria,
            preco=Decimal(str(preco)),
            **extras,
        )
        return self.repositorio.salvar(produto)

    def obter(self, produto_id):
        produto = self.repositorio.buscar_por_id(produto_id)
        if produto is None:
            raise ProdutoNaoEncontrado(f"Não existe produto com id {produto_id}.")
        return produto

    def atualizar_preco(self, produto_id, novo_preco):
        produto = self.obter(produto_id)
        return self.repositorio.salvar(replace(produto, preco=Decimal(str(novo_preco))))

    def desativar(self, produto_id):
        produto = self.obter(produto_id)
        return self.repositorio.salvar(replace(produto, ativo=False))

    def listar_ativos(self, categoria=None):
        produtos = [p for p in self.repositorio.listar() if p.ativo]
        if categoria is not None:
            produtos = [p for p in produtos if p.categoria == categoria]
        return produtos

    def buscar(self, termo):
        alvo = _normalizar(termo)
        return [p for p in self.listar_ativos() if alvo in _normalizar(p.nome)]

    def orcamento(self, produto_id, quantidade, regra=None):
        if quantidade < 1:
            raise ValueError("A quantidade deve ser pelo menos 1.")
        produto = self.obter(produto_id)
        regra = regra or SemDesconto()
        return regra.total(produto.preco, quantidade)
