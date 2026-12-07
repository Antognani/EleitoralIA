import random

from modelos import candidatos
from agentes import decidir_voto
from utilidade import calcular_utilidade

def executar_eleicao(populacao, candidatos_disponiveis=None):
    candidatos_avaliados = (candidatos if candidatos_disponiveis is None else candidatos_disponiveis)
    votos = {candidato: 0 for candidato in candidatos_avaliados}

    resultado_individual = []

    for eleitor in populacao:

        candidato_escolhido = decidir_voto(eleitor, candidatos_avaliados)

        votos[candidato_escolhido] += 1 #contabiliza o voto 

        compatibilidade = calcular_utilidade(eleitor, candidatos_avaliados[candidato_escolhido])

        registro = {
            "perfil": eleitor["perfil"],
            "voto": candidato_escolhido,
            "compatibilidade": compatibilidade
        }

        resultado_individual.append(registro)
    
    resultado = {
        "total_eleitores": len(populacao),
        "votos": votos,
        "resultado_individual": resultado_individual

    }

    return resultado

def executar_segundo_turno(populacao, resultado_primeiro_turno):
    votos_primeiro_turno = resultado_primeiro_turno["votos"]
    total_eleitores = resultado_primeiro_turno["total_eleitores"]
    vencedor_primeiro_turno = max(
        votos_primeiro_turno,
        key=votos_primeiro_turno.get
    )
    if votos_primeiro_turno[vencedor_primeiro_turno] > total_eleitores / 2:
        return None

    #embaralha antes de ordenar para que empate na vaga do segundo turno seja decidido por sorteio
    candidatos_embaralhados = random.sample(list(votos_primeiro_turno), len(votos_primeiro_turno))
    candidatos_finalistas = sorted(
        candidatos_embaralhados,
        key=votos_primeiro_turno.get,
        reverse=True
    )[:2]
    candidatos_segundo_turno = {
        nome: candidatos[nome]
        for nome in candidatos_finalistas
    }

    resultado = executar_eleicao(populacao, candidatos_segundo_turno)
    votos = resultado["votos"]
    empate = votos[candidatos_finalistas[0]] == votos[candidatos_finalistas[1]]

    if empate:
        vencedor = random.choice(candidatos_finalistas)
    else:
        vencedor = max(votos, key=votos.get)

    return {
        "candidatos": candidatos_finalistas,
        "resultado": resultado,
        "vencedor": vencedor,
        "empate": empate
    }
