import pytest

from modelos import propostas
from populacao import gerar_eleitor, gerar_populacao, perfis, variar_valor


def test_populacao_tem_a_quantidade_pedida():
    assert len(gerar_populacao(250)) == 250


def test_eleitor_tem_preferencias_validas_e_pesos_normalizados():
    for eleitor in gerar_populacao(300):
        assert set(eleitor["preferencias"]) == set(propostas)
        assert all(0 <= valor <= 100 for valor in eleitor["preferencias"].values())
        assert sum(eleitor["pesos"].values()) == pytest.approx(1)
        assert all(peso > 0 for peso in eleitor["pesos"].values())


def test_perfil_com_peso_zero_nao_aparece_na_populacao():
    distribuicao = {perfil: 0 for perfil in perfis}
    distribuicao["Liberal"] = 1

    assert {eleitor["perfil"] for eleitor in gerar_populacao(100, distribuicao)} == {"Liberal"}


def test_variacao_fica_entre_0_e_100_e_no_maximo_15_pontos():
    for _ in range(500):
        assert 0 <= variar_valor(0) <= 15
        assert 85 <= variar_valor(100) <= 100
        assert 35 <= variar_valor(50) <= 65


def test_eleitores_do_mesmo_perfil_nao_sao_identicos():
    eleitores = [gerar_eleitor("Conservador") for _ in range(20)]
    preferencias_distintas = {tuple(eleitor["preferencias"].values()) for eleitor in eleitores}

    assert len(preferencias_distintas) > 1
