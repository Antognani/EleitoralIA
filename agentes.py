from modelos import candidatos
from utilidade import calcular_utilidade

#itera sobre o dict dos candidatos pra determinado eleitor seguindo a func de utilidade
def avaliar_candidatos(eleitor, candidatos_disponiveis=None):
    compatibilidades = {}
    candidatos_avaliados = (candidatos if candidatos_disponiveis is None else candidatos_disponiveis)

    for nome, candidato in candidatos_avaliados.items():
        utilidade = calcular_utilidade(eleitor, candidato)
        compatibilidades[nome] = utilidade

    return compatibilidades

#usa max() pra identificar a maior comparibilidade
def decidir_voto(eleitor, candidatos_disponiveis=None):
    compatibilidades = avaliar_candidatos(eleitor, candidatos_disponiveis)

    candidato_escolhido = max(
        compatibilidades,
        key=compatibilidades.get #esse parâmetro é para que seja comparado os valores do dict e não os nomes literalmente
    )

    return candidato_escolhido
