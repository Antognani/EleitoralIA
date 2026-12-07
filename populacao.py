import random
from modelos import propostas

perfis = {
    "Progressista": {
        "preferencias": {
            "privatizar_estatais": 45,
            "casamento_gay": 95,
            "proibir_aborto": 15,
            "porte_armas": 10,
            "programas_sociais": 80,
            "liberar_maconha": 80
        },
        "pesos": {
            "privatizar_estatais": 0.15,
            "casamento_gay": 0.25,
            "proibir_aborto": 0.20,
            "porte_armas": 0.10,
            "programas_sociais": 0.15,
            "liberar_maconha": 0.15
        }
    },
    "Liberal": {
        "preferencias": {
            "privatizar_estatais": 95,
            "casamento_gay": 90,
            "proibir_aborto": 25,
            "porte_armas": 65,
            "programas_sociais": 20,
            "liberar_maconha": 85
        },
        "pesos": {
            "privatizar_estatais": 0.30,
            "casamento_gay": 0.15,
            "proibir_aborto": 0.15,
            "porte_armas": 0.10,
            "programas_sociais": 0.15,
            "liberar_maconha": 0.15
        }
    },
    "Conservador": {
        "preferencias": {
            "privatizar_estatais": 30,
            "casamento_gay": 10,
            "proibir_aborto": 95,
            "porte_armas": 40,
            "programas_sociais": 75,
            "liberar_maconha": 0
        },
        "pesos": {
            "privatizar_estatais": 0.15,
            "casamento_gay": 0.20,
            "proibir_aborto": 0.25,
            "porte_armas": 0.10,
            "programas_sociais": 0.20,
            "liberar_maconha": 0.10
        }
    },
    "Independente": {
        "preferencias": {
            "privatizar_estatais": 75,
            "casamento_gay": 65,
            "proibir_aborto": 55,
            "porte_armas": 65,
            "programas_sociais": 85,
            "liberar_maconha": 35
        },
        "pesos": {
            "privatizar_estatais": 0.20,
            "casamento_gay": 0.05,
            "proibir_aborto": 0.15,
            "porte_armas": 0.20,
            "programas_sociais": 0.30,
            "liberar_maconha": 0.10
        }
    },
    "Comunista": {
        "preferencias": {
            "privatizar_estatais": 0,
            "casamento_gay": 70,
            "proibir_aborto": 35,
            "porte_armas": 60,
            "programas_sociais": 100,
            "liberar_maconha": 25
        },
        "pesos": {
            "privatizar_estatais": 0.35,
            "casamento_gay": 0.05,
            "proibir_aborto": 0.05,
            "porte_armas": 0.15,
            "programas_sociais": 0.30,
            "liberar_maconha": 0.10
        }
    }
}

#vareia rs
#gera pequenas diferenças nas preferencias de cada eleitor para gerar divergencia mesmo no mesmo perfil
def variar_valor(valor):
    variacao = random.randint(-15, 15)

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