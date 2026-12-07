import pytest

from agentes import avaliar_candidatos, decidir_voto
from modelos import candidatos, propostas


def eleitor_igual_a(nome_candidato):
    return {
        "preferencias": dict(candidatos[nome_candidato]),
        "pesos": {proposta: 1 / len(propostas) for proposta in propostas},
    }


def test_agente_avalia_todos_os_candidatos_por_padrao():
    nome = "André Freixo (Partido Socialista)"
    compatibilidades = avaliar_candidatos(eleitor_igual_a(nome))

    assert set(compatibilidades) == set(candidatos)
    assert compatibilidades[nome] == pytest.approx(1)
    assert all(0 <= valor <= 1 for valor in compatibilidades.values())


def test_agente_vota_no_candidato_mais_compativel():
    for nome in candidatos:
        assert decidir_voto(eleitor_igual_a(nome)) == nome


def test_agente_so_considera_os_candidatos_disponiveis():
    #no segundo turno o agente escolhe entre os finalistas, mesmo que seu preferido tenha ficado de fora
    finalistas = {
        nome: candidatos[nome]
        for nome in ["Jair Antonio (Partido Evangelista)", "Ismenia Tebet (Partido Centralista)"]
    }
    eleitor = eleitor_igual_a("André Freixo (Partido Socialista)")

    assert set(avaliar_candidatos(eleitor, finalistas)) == set(finalistas)
    assert decidir_voto(eleitor, finalistas) == "Ismenia Tebet (Partido Centralista)"
