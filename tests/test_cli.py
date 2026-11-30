from catalogo.cli import main


def test_listar_mostra_alergenicos_e_prazo(capsys):
    assert main(["listar"]) == 0
    saida = capsys.readouterr().out
    assert "Brigadeiro gourmet" in saida
    assert "contém: leite" in saida
    assert "encomendar com 2d" in saida


def test_busca_sem_resultado_avisa(capsys):
    main(["buscar", "cheesecake"])
    assert "Nada encontrado." in capsys.readouterr().out


def test_orcamento_padrao_aplica_desconto_da_casa(capsys):
    assert main(["orcamento", "1", "100"]) == 0
    assert "R$ 315.00" in capsys.readouterr().out


def test_orcamento_sem_desconto(capsys):
    main(["orcamento", "1", "100", "--desconto", "nenhum"])
    assert "R$ 350.00" in capsys.readouterr().out


def test_orcamento_com_percentual_escolhido(capsys):
    main(["orcamento", "1", "100", "--desconto", "percentual", "--percentual", "15"])
    assert "R$ 297.50" in capsys.readouterr().out


def test_orcamento_com_quantidade_zero_mostra_erro_sem_travar(capsys):
    assert main(["orcamento", "1", "0"]) == 1
    assert "pelo menos 1" in capsys.readouterr().out
