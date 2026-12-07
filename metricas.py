def calcular_percentuais(resultado): #CALCULA O PERCENTUAL DE VOTOS DE CADA CANDIDATO
    votos = resultado["votos"]
    total_eleitores = resultado["total_eleitores"]

    percentuais = {} 

    for candidato, quantidade in votos.items():
        if total_eleitores > 0:
            percentual = (quantidade / total_eleitores) * 100
        else:
            percentual = 0

        percentuais[candidato] = percentual
    return percentuais

def identificar_vencedor(resultado): #IDENTIFICA O CANDIDATO COM MAIOR QUANTIDADE DE VOTOS
    votos = resultado["votos"]
   
    vencedor = max(votos, key=votos.get)

    return vencedor

def calcular_compatibilidade_media(resultado): #CALCULA A COMPATIBILIDADE MÉDIA DOS ELEITORES COM OS CANDIDATOS
    eleitores = resultado["resultado_individual"]

    if len(eleitores) == 0:
        return 0

    soma = 0

    for eleitor in eleitores:
        soma += eleitor["compatibilidade"]

    media = soma / len(eleitores)
    return media

def distribuicao_por_perfil(resultado): #CALCULA A DISTRIBUIÇÃO DE VOTOS POR PERFIL DE ELEITOR
    eleitores = resultado["resultado_individual"]
    candidatos = resultado["votos"]

    distribuicao = {}

    for eleitor in eleitores:
        perfil = eleitor["perfil"]
        candidato = eleitor["voto"]

        if perfil not in distribuicao:
            distribuicao[perfil] = {}
            for candidato in candidatos:
                distribuicao[perfil][candidato] = 0

        distribuicao[perfil][candidato] += 1
    return distribuicao