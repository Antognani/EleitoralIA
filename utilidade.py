from modelos import propostas

def calcular_utilidade(eleitor, candidato):
    utilidade_total = 0

    for proposta in propostas:
        preferencia = eleitor["preferencias"][proposta]
        peso = eleitor["pesos"][proposta]
        valor_candidato = candidato[proposta]

        diferenca = abs(preferencia - valor_candidato)

        compatibilidade = 1 - (diferenca /100)

        utilidade_total += peso * compatibilidade

    return utilidade_total
