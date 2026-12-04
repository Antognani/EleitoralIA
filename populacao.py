import random
from modelos import propostas

perfis = {
    "Progressista": {
        "preferencias":{
            "privatizar_estatais": 20,
            "casamento_gay": 85,
            "proibir_aborto": 15,
            "porte_armas": 10,
            "programas_sociais": 80,
            "liberar_maconha": 90
        },
        "pesos": {
            "privatizar_estatais": 0.10,
            "casamento_gay": 0.20,
            "proibir_aborto": 0.15,
            "porte_armas": 0.10,
            "programas_sociais": 0.30,
            "liberar_maconha": 0.15
        }
    },
    "Liberal": {
        "preferencias":{
            "privatizar_estatais": 85,
            "casamento_gay": 65,
            "proibir_aborto": 45,
            "porte_armas": 80,
            "programas_sociais": 10,
            "liberar_maconha": 75
        },
        "pesos": {
            "privatizar_estatais": 0.35,
            "casamento_gay": 0.15,
            "proibir_aborto": 0.10,
            "porte_armas": 0.20,
            "programas_sociais": 0.05 ,
            "liberar_maconha": 0.15
        }
    },
    "Conservador": {
        "preferencias":{
            "privatizar_estatais": 75,
            "casamento_gay": 5,
            "proibir_aborto": 95,
            "porte_armas": 90,
            "programas_sociais": 25,
            "liberar_maconha": 5
        },
        "pesos": {
            "privatizar_estatais": 0.20,
            "casamento_gay": 0.5,
            "proibir_aborto": 0.30,
            "porte_armas": 0.30,
            "programas_sociais": 0.10,
            "liberar_maconha": 0.5
        }
    },
        "Independente": {
        "preferencias":{
            "privatizar_estatais": 60,
            "casamento_gay": 50,
            "proibir_aborto": 60,
            "porte_armas": 40,
            "programas_sociais": 45,
            "liberar_maconha": 30
        },
        "pesos": {
            "privatizar_estatais": 0.20,
            "casamento_gay": 0.15,
            "proibir_aborto": 0.15,
            "porte_armas": 0.15,
            "programas_sociais": 0.20,
            "liberar_maconha": 0.15
        }
    },
        "Comunista": {
        "preferencias":{
            "privatizar_estatais": 5,
            "casamento_gay": 50,
            "proibir_aborto": 10,
            "porte_armas": 90,
            "programas_sociais": 90,
            "liberar_maconha": 100
        },
        "pesos": {
            "privatizar_estatais": 0.10,
            "casamento_gay": 0.20,
            "proibir_aborto": 0.10,
            "porte_armas": 0.15,
            "programas_sociais": 0.35,
            "liberar_maconha": 0.10
        }
    }
}

#vareia rs
#gera pequenas diferenças nas preferencias de cada eleitor para gerar divergencia mesmo no mesmo perfil
def variar_valor(valor):
    variacao = random.randint(-10, 10)

    novo_valor = valor + variacao

    return max(0, min(100, novo_valor))

#recebe um perfil e gera um eleitor com pesos e preferencias proprios
def gerar_eleitor(perfil):
    preferencias = {}
    pesos = {}

    for proposta in propostas:
        valor = perfis[perfil]["preferencias"][proposta]
        preferencias[proposta] = variar_valor(valor)

        peso = perfis[perfil]["pesos"][proposta]
        pesos[proposta] = peso + random.uniform(-0.03, 0.03)

    soma_pesos = sum (pesos.values()) #normalizacao que soma os pesos para dar = 1

    for proposta in propostas:
        pesos[proposta] = pesos[proposta] / soma_pesos

    eleitor = {
        "perfil": perfil,
        "preferencias": preferencias,
        "pesos": pesos
    }

    return eleitor

#recebe a quantidade de eleitores e gera a população artificial
def gerar_populacao(quantidade, distribuicao=None):
    if distribuicao is None:
        distribuicao = {perfil: 1 for perfil in perfis}

    nomes_perfis = list(perfis.keys())

    pesos_distribuicao = [distribuicao.get(perfil, 0) for perfil in nomes_perfis]

    if any(peso <0 for peso in pesos_distribuicao):
        raise valueError("A distribuicao precisa ser não negativa.")

    if sum(pesos_distribuicao) == 0:
        raise ValueError("A distribuicao precisa ter algum peso positivo.")

    populacao = []

    for i in range(quantidade):
        perfil = random.choices(
            nomes_perfis,
            weights=pesos_distribuicao,
            k=1
        )[0]
    
        eleitor = gerar_eleitor(perfil)
    
        populacao.append(eleitor)

    return populacao