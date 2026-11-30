# Catálogo da Confeitaria Maria Farinha

Catálogo de produtos de uma confeitaria fictícia, feito para o trabalho prático A3 de
*Modelos, métodos e técnicas da engenharia de software*.

Autores: Igor Eduardo David Barros Gama e Júlia Victoria Sampaio Lopes.

## O que faz

- lista os produtos (com alergênicos e prazo de encomenda);
- busca por nome sem se importar com acento ou maiúscula;
- filtra por categoria;
- calcula o total de uma encomenda aplicando uma regra de desconto à escolha
  (nenhum, percentual ou por quantidade), com o padrão Strategy.

Cadastrar, editar preço e ocultar produto (RF01) existem no serviço e são testados;
a CLI não os expõe porque o repositório atual é em memória (nada seria gravado).

## Como rodar

Precisa de Python 3.10 ou mais novo.

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m catalogo listar
PYTHONPATH=src python -m catalogo listar --categoria bolos
PYTHONPATH=src python -m catalogo buscar "pao de mel"
PYTHONPATH=src python -m catalogo orcamento 1 100
PYTHONPATH=src python -m catalogo orcamento 1 100 --desconto nenhum
PYTHONPATH=src python -m catalogo orcamento 1 100 --desconto percentual --percentual 15
```

No Windows (PowerShell), troque a variável por `$env:PYTHONPATH="src"` antes do comando.

## Testes

```bash
pytest -v
```

O mesmo comando roda no GitHub Actions a cada push (`.github/workflows/main.yml`).

## Estrutura

```
src/catalogo/
  modelos.py         Produto e Categoria
  descontos.py       regras de desconto (Strategy) e criar_regra
  dados_exemplo.py   6 produtos de exemplo
  repositorio.py     guarda os produtos (em memória)
  servico.py         regras de negócio do catálogo
  cli.py             interface de linha de comando
tests/               24 testes unitários (pytest)
```
