# Catálogo da Confeitaria Maria Farinha

Catálogo de produtos de uma confeitaria fictícia, feito para o trabalho prático A3 de
*Modelos, métodos e técnicas da engenharia de software*.

Autores: Igor Eduardo David Barros Gama e Júlia Victoria Sampaio Lopes.

## O que faz

- lista os produtos (com alergênicos e prazo de encomenda);
- busca por nome sem se importar com acento ou maiúscula;
- filtra por categoria;
- calcula o total de uma encomenda aplicando uma regra de desconto (padrão Strategy).

## Como rodar

Precisa de Python 3.10 ou mais novo.

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m catalogo listar
PYTHONPATH=src python -m catalogo listar --categoria bolos
PYTHONPATH=src python -m catalogo buscar "pao de mel"
PYTHONPATH=src python -m catalogo orcamento 1 100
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
  descontos.py       regras de desconto (Strategy)
  repositorio.py     guarda os produtos (em memória)
  servico.py         regras de negócio do catálogo
  cli.py             interface de linha de comando
tests/               testes unitários (pytest)
```
