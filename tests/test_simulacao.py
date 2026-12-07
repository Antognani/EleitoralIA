import random

from simulacao import executar_eleicao, executar_segundo_turno
from populacao import gerar_populacao


def primeiro_turno(votos):
    return {"total_eleitores": sum(votos.values()), "votos": votos, "resultado_individual": []}


def test_maioria_absoluta_no_primeiro_turno_dispensa_segundo_turno():
    votos = {"Jair Antonio (Partido Evangelista)": 51, "André Freixo (Partido Socialista)": 49}
    assert executar_segundo_turno([], primeiro_turno(votos)) is None


def test_exatamente_metade_dos_votos_leva_ao_segundo_turno():
    populacao = gerar_populacao(10)
    votos = {
        "Jair Antonio (Partido Evangelista)": 5,
        "André Freixo (Partido Socialista)": 3,
        "Ismenia Tebet (Partido Centralista)": 2,
    }
    segundo_turno = executar_segundo_turno(populacao, primeiro_turno(votos))
    assert segundo_turno["candidatos"] == ["Jair Antonio (Partido Evangelista)", "André Freixo (Partido Socialista)"]
    assert sum(segundo_turno["resultado"]["votos"].values()) == 10


def test_empate_na_vaga_do_segundo_turno_e_sorteado():
    random.seed(0)
    votos = {
        "Jair Antonio (Partido Evangelista)": 4,
        "André Freixo (Partido Socialista)": 3,
        "Ismenia Tebet (Partido Centralista)": 3,
    }
    segundos_colocados = {
        executar_segundo_turno([], primeiro_turno(votos))["candidatos"][1]
        for _ in range(50)
    }
    assert segundos_colocados == {"André Freixo (Partido Socialista)", "Ismenia Tebet (Partido Centralista)"}


def test_eleicao_contabiliza_um_voto_por_eleitor():
    populacao = gerar_populacao(200)
    assert sum(executar_eleicao(populacao)["votos"].values()) == 200
