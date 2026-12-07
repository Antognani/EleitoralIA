from modelos import candidatos
from agentes import decidir_voto
from utilidade import calcular_utilidade

def executar_eleicao(populacao):
    votos = {}

    for candidato in candidatos:
        votos[candidato] = 0
    
    resultado_individual = []

    for eleitor in populacao:

        candidato_escolhido = decidir_voto(eleitor)

        votos[candidato_escolhido] += 1 #contabiliza o voto 

        compatibilidade = calcular_utilidade(eleitor, candidatos[candidato_escolhido])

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