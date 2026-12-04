from modelos import candidatos
from utilidade import calcular_utilidade

#itera sobre o dict dos candidatos pra determinado eleitor seguindo a func de utilidade
def avaliar_candidatos(eleitor):
    compatibilidades = {}

    for nome, candidato in candidatos.items():
        utilidade = calcular_utilidade(eleitor, candidato)
        compatibilidades[nome] = utilidade

    return compatibilidades

#usa max() pra identificar a maior comparibilidade
def decidir_voto(eleitor):
    compatibilidades = avaliar_candidatos(eleitor)

    candidato_escolhido = max(
        compatibilidades,
        key=compatibilidades.get #esse parâmetro é para que seja comparado os valores do dict e não os nomes literalmente
    )

    return candidato_escolhido
