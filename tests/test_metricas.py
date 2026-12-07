import pytest

from metricas import calcular_compatibilidade_media, calcular_percentuais, distribuicao_por_perfil


def resultado(registros, candidatos=("A", "B")):
    votos = {candidato: 0 for candidato in candidatos}
    for registro in registros:
        votos[registro["voto"]] += 1
    return {"total_eleitores": len(registros), "votos": votos, "resultado_individual": registros}


def registro(perfil, voto, compatibilidade):
    return {"perfil": perfil, "voto": voto, "compatibilidade": compatibilidade}


REGISTROS = [
    registro("Liberal", "A", 0.9),
    registro("Liberal", "A", 0.7),
    registro("Liberal", "B", 0.6),
    registro("Comunista", "A", 0.8),
]


def test_percentuais_de_cada_candidato_somam_100():
    percentuais = calcular_percentuais(resultado(REGISTROS))

    assert percentuais == pytest.approx({"A": 75, "B": 25})


def test_compatibilidade_media_dos_votos():
    assert calcular_compatibilidade_media(resultado(REGISTROS)) == pytest.approx(0.75)


def test_distribuicao_conta_votos_por_perfil_incluindo_candidatos_sem_voto():
    distribuicao = distribuicao_por_perfil(resultado(REGISTROS))

    assert distribuicao == {
        "Liberal": {"A": 2, "B": 1},
        "Comunista": {"A": 1, "B": 0},
    }


def test_eleicao_sem_eleitores_nao_quebra():
    vazio = resultado([])

    assert calcular_percentuais(vazio) == {"A": 0, "B": 0}
    assert calcular_compatibilidade_media(vazio) == 0
    assert distribuicao_por_perfil(vazio) == {}
