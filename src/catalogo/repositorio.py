from abc import ABC, abstractmethod


class RepositorioProdutos(ABC):
    @abstractmethod
    def salvar(self, produto): ...

    @abstractmethod
    def buscar_por_id(self, produto_id): ...

    @abstractmethod
    def listar(self): ...

    @abstractmethod
    def proximo_id(self): ...


class RepositorioMemoria(RepositorioProdutos):
    """Guarda tudo em um dicionário. Serve para a demo e para os testes;
    trocar por SQLite depois só exige outra classe com os mesmos métodos."""

    def __init__(self):
        self._produtos = {}

    def salvar(self, produto):
        self._produtos[produto.id] = produto
        return produto

    def buscar_por_id(self, produto_id):
        return self._produtos.get(produto_id)

    def listar(self):
        return sorted(self._produtos.values(), key=lambda p: p.id)

    def proximo_id(self):
        return max(self._produtos, default=0) + 1
