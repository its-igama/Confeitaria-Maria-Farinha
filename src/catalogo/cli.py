import argparse

from .dados_exemplo import carregar
from .descontos import (PERCENTUAL_DA_CASA, QUANTIDADE_MINIMA_DA_CASA,
                        criar_regra)
from .modelos import Categoria
from .repositorio import RepositorioMemoria
from .servico import CatalogoService, ProdutoNaoEncontrado


def _linha(p):
    extra = f" (encomendar com {p.antecedencia_dias}d)" if p.sob_encomenda else ""
    alergenicos = ", ".join(p.alergenicos) if p.alergenicos else "nenhum"
    return (f"[{p.id}] {p.nome} - R$ {p.preco:.2f}/{p.unidade}{extra}"
            f" | contém: {alergenicos}")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="catalogo")
    sub = parser.add_subparsers(dest="comando", required=True)

    lista = sub.add_parser("listar", help="mostra o catálogo")
    lista.add_argument("--categoria", choices=[c.name.lower() for c in Categoria])

    busca = sub.add_parser("buscar", help="procura por nome")
    busca.add_argument("termo")

    orc = sub.add_parser("orcamento", help="calcula o total de uma encomenda")
    orc.add_argument("produto_id", type=int)
    orc.add_argument("quantidade", type=int)
    orc.add_argument("--desconto", choices=["nenhum", "percentual", "quantidade"],
                     default="quantidade",
                     help="regra de desconto (padrão: por quantidade)")
    orc.add_argument("--percentual", type=float, default=PERCENTUAL_DA_CASA)
    orc.add_argument("--minimo", type=int, default=QUANTIDADE_MINIMA_DA_CASA,
                     help="quantidade mínima para o desconto por quantidade")

    args = parser.parse_args(argv)

    repo = RepositorioMemoria()
    carregar(repo)
    servico = CatalogoService(repo)

    if args.comando == "listar":
        categoria = Categoria[args.categoria.upper()] if args.categoria else None
        for p in servico.listar_ativos(categoria):
            print(_linha(p))
    elif args.comando == "buscar":
        achados = servico.buscar(args.termo)
        print("\n".join(_linha(p) for p in achados) or "Nada encontrado.")
    elif args.comando == "orcamento":
        try:
            regra = criar_regra(args.desconto, args.percentual, args.minimo)
            total = servico.orcamento(args.produto_id, args.quantidade, regra)
        except (ProdutoNaoEncontrado, ValueError) as erro:
            print(erro)
            return 1
        print(f"Total: R$ {total:.2f}")
    return 0
