import pytest

from modelos import propostas
from utilidade import calcular_utilidade


def eleitor(preferencia, pesos=None):
    if pesos is None:
        pesos = {proposta: 1 / len(propostas) for proposta in propostas}
    return {"preferencias": {proposta: preferencia for proposta in propostas}, "pesos": pesos}


def candidato(valor):
    return {proposta: valor for proposta in propostas}


def test_preferencias_identicas_dao_compatibilidade_total():
    assert calcular_utilidade(eleitor(70), candidato(70)) == pytest.approx(1)


def test_posicoes_opostas_dao_compatibilidade_zero():
    assert calcular_utilidade(eleitor(0), candidato(100)) == pytest.approx(0)


def test_diferenca_de_50_pontos_da_metade_da_compatibilidade():
    assert calcular_utilidade(eleitor(25), candidato(75)) == pytest.approx(0.5)


def test_tema_com_mais_peso_influencia_mais_a_utilidade():
    #eleitor da peso 0.9 ao primeiro tema e divide o resto entre os demais
    tema_principal = propostas[0]
    pesos = {proposta: 0.1 / (len(propostas) - 1) for proposta in propostas}
    pesos[tema_principal] = 0.9

    concorda_no_tema_principal = candidato(0)
    concorda_no_tema_principal[tema_principal] = 100
    discorda_no_tema_principal = candidato(100)
    discorda_no_tema_principal[tema_principal] = 0

    utilidade_concorda = calcular_utilidade(eleitor(100, pesos), concorda_no_tema_principal)
    utilidade_discorda = calcular_utilidade(eleitor(100, pesos), discorda_no_tema_principal)

    assert utilidade_concorda == pytest.approx(0.9)
    assert utilidade_discorda == pytest.approx(0.1)
