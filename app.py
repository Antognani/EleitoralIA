import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time

from modelos import candidatos, propostas, nomes_propostas
from populacao import gerar_populacao, perfis
from simulacao import executar_eleicao, executar_segundo_turno

from metricas import (calcular_percentuais, calcular_compatibilidade_media, distribuicao_por_perfil)

#CONFIGURAÇÕES DAS CORES DE CADA UM
# Cores dos candidatos
CORES_CANDIDATOS = {
    "Jair Antonio (Partido Evangelista)": {
        "principal": "#16803C",
        "secundaria": "#FFDF00"
    },

    "Guilherme Santos (Partido Anarcocapitalista)": {
        "principal": "#F5D000",
        "secundaria": "#171717"
    },

    "Brunno Inácio da Silva (Partido Trabalhista)": {
        "principal": "#D62828",
        "secundaria": "#D62828"
    },

    "André Freixo (Partido Socialista)": {
        "principal": "#171717",
        "secundaria": "#D71920"
    },

    "Ismenia Tebet (Partido Centralista)": {
        "principal": "#2446A8",
        "secundaria": "#852BBF"
    }
}

# grafico de votacao com as cores dos candidatos
def criar_grafico_votacao(df):
    df = df.sort_values("Votos", ascending=False)
    nomes = df["Candidato"].tolist()
    votos = df["Votos"].tolist()
    total_votos = sum(votos)
    rotulos = [
        f"{quantidade} ({quantidade / total_votos * 100:.2f}%)"
        if total_votos else f"{quantidade} (0.00%)"
        for quantidade in votos
    ]

    cores_principais = [
        CORES_CANDIDATOS[nome]["principal"]
        for nome in nomes]

    cores_secundarias = [
        CORES_CANDIDATOS[nome]["secundaria"]
        for nome in nomes]

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=votos,
        y=nomes,
        orientation="h",

        text=rotulos,
        textposition="outside",

        marker=dict(
            color=cores_principais,

            line=dict(
                color=cores_secundarias,
                width=2
            ),

            pattern=dict(
                shape="/",
                fgcolor=cores_secundarias,
                fillmode="overlay",
                solidity=0.3,
                size=9
            )
        )
    ))

    fig.update_layout(
        title="Resultado da votação",
        xaxis_title="Quantidade de votos",
        yaxis_title="Candidatos",
        height=400,
        showlegend=False,
        margin=dict(l=280, r=40, t=60, b=40)
    )

    fig.update_yaxes(autorange="reversed")

    return fig

def criar_grafico_variacao_perfil(perfil, votos_primeiro_turno, votos_segundo_turno):
    nomes_candidatos = list(votos_primeiro_turno)
    total_primeiro_turno = sum(votos_primeiro_turno.values())
    total_segundo_turno = sum(votos_segundo_turno.values())

    fig = go.Figure()

    for turno, votos, total, cor in (
        ("Primeiro turno", votos_primeiro_turno, total_primeiro_turno, "#3985C9"),
        ("Segundo turno", votos_segundo_turno, total_segundo_turno, "#E0A33A")
    ):
        percentuais = [
            votos.get(candidato, 0) / total * 100 if total else 0
            for candidato in nomes_candidatos
        ]
        rotulos = [
            f"{percentual:.1f}%" if percentual else ""
            for percentual in percentuais
        ]

        fig.add_trace(go.Bar(
            name=turno,
            x=percentuais,
            y=nomes_candidatos,
            orientation="h",
            text=rotulos,
            textposition="outside",
            marker_color=cor
        ))

    fig.update_layout(
        title=f"Variação dos votos: {perfil}",
        barmode="group",
        xaxis_title="Percentual dos votos do perfil",
        yaxis_title="",
        xaxis=dict(range=[0, 110], dtick=20, ticksuffix="%"),
        height=380,
        margin=dict(l=280, r=60, t=60, b=40),
        legend=dict(orientation="h", y=1.12)
    )
    fig.update_yaxes(autorange="reversed")

    return fig

def sincronizar_campos(origem, destino): #sincronizar os slides (importante)
    st.session_state[destino] = st.session_state[origem]

st.set_page_config(
    page_title="Eleitoral.IA",
    page_icon="🗳️",
    layout="wide")

st.title("Eleitoral.IA")
st.write("Simulador de eleições presidenciais com agentes inteligentes.")

st.divider()

# configfuracoes da eleicao
st.sidebar.header("Configurar eleição")

#inicializa os valores dos eleitores

if "eleitores_slider" not in st.session_state:
    st.session_state["eleitores_slider"] = 1000

if "eleitores_numero" not in st.session_state:
    st.session_state["eleitores_numero"] = 1000


#qtde de eleitores
st.sidebar.subheader("Quantidade de eleitores")

col_slider, col_numero = st.sidebar.columns([4, 1])

col_slider.slider(
    "Quantidade",
    min_value=100,
    max_value=800000,
    step=100,
    key="eleitores_slider",
    on_change=sincronizar_campos,
    args=("eleitores_slider", "eleitores_numero")
)

col_numero.number_input(
    "Quantidade",
    min_value=100,
    max_value=800000,
    step=100,
    key="eleitores_numero",
    on_change=sincronizar_campos,
    args=("eleitores_numero", "eleitores_slider"),
    label_visibility="collapsed"
)

#distribuicao dos perfis
st.sidebar.subheader("Distribuição da população")

distribuicao = {}

for i, perfil in enumerate(perfis):

    chave_slider = f"perfil_slider_{i}"
    chave_numero = f"perfil_numero_{i}"

    #inicializa os valores
    if chave_slider not in st.session_state:
        st.session_state[chave_slider] = 25

    if chave_numero not in st.session_state:
        st.session_state[chave_numero] = 25

    col_slider, col_numero = st.sidebar.columns([4, 1])

    col_slider.slider(
        perfil,
        min_value=0,
        max_value=100,
        step=1,
        key=chave_slider,
        on_change=sincronizar_campos,
        args=(chave_slider, chave_numero)
    )

    col_numero.number_input(
        perfil,
        min_value=0,
        max_value=100,
        step=1,
        key=chave_numero,
        on_change=sincronizar_campos,
        args=(chave_numero, chave_slider),
        label_visibility="collapsed"
    )

    distribuicao[perfil] = st.session_state[chave_slider]

st.sidebar.caption(
    "Os valores representam pesos relativos, então não precisam somar 100 necessariamente."
)

#execucao da eleicao

if st.sidebar.button("Executar eleição", type="primary"):
    if sum(distribuicao.values()) == 0:
        st.sidebar.error(
            "Pelo menos um perfil precisa ter valor maior que zero.")
    else:
        quantidade = st.session_state["eleitores_slider"]

        #contagem de tempo inicial
        inicio_total = time.perf_counter()
        inicio_geracao = time.perf_counter()

        populacao = gerar_populacao(
            quantidade,
            distribuicao)
        
        tempo_geracao = time.perf_counter() - inicio_geracao

        #inicio
        inicio_eleicao = time.perf_counter()

        resultado_primeiro_turno = executar_eleicao(populacao)
        segundo_turno = executar_segundo_turno(
            populacao,
            resultado_primeiro_turno
        )
        tempo_eleicao = time.perf_counter() - inicio_eleicao

        #tempo total
        tempo_total = time.perf_counter() - inicio_total

        st.session_state["ultima_eleicao"] = {
            "resultado": resultado_primeiro_turno,
            "segundo_turno": segundo_turno,
            "quantidade": quantidade,
            "distribuicao": distribuicao.copy(),
            "tempo_geracao": tempo_geracao,
            "tempo_eleicao": tempo_eleicao,
            "tempo_total": tempo_total
        }

#exibicao
if "ultima_eleicao" not in st.session_state:

    st.info("Configure a população e execute uma eleição para visualizar os resultados.")

else:
    eleicao = st.session_state["ultima_eleicao"]
    resultado = eleicao["resultado"]
    segundo_turno = eleicao["segundo_turno"]
    houve_segundo_turno = segundo_turno is not None
    resultado_final = (
        segundo_turno["resultado"] if houve_segundo_turno else resultado
    )

    aba_eleicao, aba_desempenho = st.tabs([
    "Resultado da eleição",
    "Desempenho"
    ])

    with aba_eleicao:
        #METRICAS ABAIXO

        percentuais = calcular_percentuais(resultado)
        percentuais_final = calcular_percentuais(resultado_final)
        vencedor = (
            segundo_turno["vencedor"]
            if houve_segundo_turno
            else max(resultado["votos"], key=resultado["votos"].get)
        )
        compatibilidade_media = calcular_compatibilidade_media(
            resultado_final
        )
        distribuicao_votos = distribuicao_por_perfil(resultado)
        distribuicao_votos_final = distribuicao_por_perfil(resultado_final)

        #INSIGHTS
        st.header("Resultados da eleição")
        col1, col2, col3 = st.columns(3)

        col1.metric("Total de eleitores", eleicao["quantidade"])
        col2.metric(
            f"Eleito: {vencedor}",
            f"{percentuais_final[vencedor]:.2f}% no "
            f"{'segundo' if houve_segundo_turno else 'primeiro'} turno"
        )
        col3.metric(
            f"Compatibilidade média no {'segundo' if houve_segundo_turno else 'primeiro'} turno",
            f"{compatibilidade_media:.2%}"
        )

        if houve_segundo_turno and segundo_turno["empate"]:
            st.warning(f"Empate no segundo turno; sorteio elegeu {vencedor}.")

        st.divider()

        st.subheader("Primeiro turno")
        dados_resultado = []

        for candidato, votos in resultado["votos"].items():
            dados_resultado.append({
                "Candidato": candidato,
                "Votos": votos,
                "Percentual": f"{percentuais[candidato]:.2f}%"
            })

        df_resultado = pd.DataFrame(dados_resultado)

        st.dataframe(df_resultado, hide_index=True, width="stretch")

        st.plotly_chart(criar_grafico_votacao(df_resultado), width="stretch")

        st.divider()

        if houve_segundo_turno:
            st.subheader("Segundo turno")
            st.caption(
                "Finalistas: " + " e ".join(segundo_turno["candidatos"])
            )
            dados_segundo_turno = [
                {"Candidato": candidato, "Votos": votos}
                for candidato, votos in resultado_final["votos"].items()
            ]
            tabela_segundo_turno = pd.DataFrame(dados_segundo_turno)
            st.plotly_chart(
                criar_grafico_votacao(tabela_segundo_turno),
                width="stretch"
            )
        else:
            st.info(
                f"{vencedor} foi eleito no primeiro turno com "
                f"{percentuais_final[vencedor]:.2f}% dos votos."
            )

        st.divider()

        #DISTIRBUIÇÃO POR PERFIL DE ELEITOR
        st.subheader("Distribuição de votos por perfil")
        for perfil in distribuicao_votos:
            st.markdown(f"**{perfil}**")
            distribuicoes_turnos = [("Primeiro turno", distribuicao_votos)]
            if houve_segundo_turno:
                distribuicoes_turnos.append(
                    ("Segundo turno", distribuicao_votos_final)
                )
            for turno, distribuicao_turno in distribuicoes_turnos:
                st.caption(turno)
                votos_perfil = distribuicao_turno[perfil]
                dados_perfil = []

                for candidato, votos in votos_perfil.items():
                    dados_perfil.append({
                        "Candidato": candidato,
                        "Votos": votos
                    })
                tabela_perfil = pd.DataFrame(dados_perfil)

                st.plotly_chart(
                    criar_grafico_votacao(tabela_perfil),
                    width="stretch",
                    key=f"distribuicao_{turno}_{perfil}"
                )

            if houve_segundo_turno:
                st.caption("Variação entre turnos")
                st.plotly_chart(
                    criar_grafico_variacao_perfil(
                        perfil,
                        distribuicao_votos[perfil],
                        distribuicao_votos_final[perfil]
                    ),
                    width="stretch",
                    key=f"variacao_perfil_{perfil}"
                )

        st.divider()

        #propostas dos candidados
        with st.expander("Propostas dos candidatos"):
            tabela_propostas = pd.DataFrame(candidatos).from_dict(candidatos, orient="index")

            tabela_propostas = tabela_propostas.rename(columns=nomes_propostas)

            tabela_propostas.index.name = "Candidato"
            st.dataframe(tabela_propostas, width="stretch", hide_index=False)
        
    with aba_desempenho:

        st.header("Desempenho dos agentes inteligentes")

        #tempos registrados
        tempo_geracao = eleicao["tempo_geracao"]
        tempo_eleicao = eleicao["tempo_eleicao"]
        tempo_total = eleicao["tempo_total"]

        quantidade = eleicao["quantidade"] * (
            2 if houve_segundo_turno else 1
        )

        #indicadores de desempenho
        if tempo_eleicao > 0:
            agentes_por_segundo = quantidade / tempo_eleicao
            tempo_medio = (tempo_eleicao / quantidade) * 1000
        else:
            agentes_por_segundo = 0
            tempo_medio = 0

        # indicadores principais
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Agentes processados",
            f"{quantidade:,}".replace(",", ".")
        )

        col2.metric(
            "Agentes por segundo",
            f"{agentes_por_segundo:,.0f}".replace(",", ".")
        )

        col3.metric(
            "Tempo médio por agente",
            f"{tempo_medio:.4f} ms"
        )

        st.divider()

       # Tempos de execucao
        st.subheader("Tempo de execução por etapa")

        fig_tempo = go.Figure()

        fig_tempo.add_trace(go.Bar(
            y=[
                "Geração da população",
                "Decisão dos agentes",
                "Tempo total da simulação"
            ],

            x=[
                tempo_geracao,
                tempo_eleicao,
                tempo_total
            ],

            orientation="h",

            marker_color=[
                "#3985C9",
                "#E0A33A",
                "#269B63"
            ],

            text=[
                f"{tempo_geracao:.4f} s",
                f"{tempo_eleicao:.4f} s",
                f"{tempo_total:.4f} s"
            ],

            textposition="outside"
        ))

        fig_tempo.update_layout(
            xaxis_title="Tempo (segundos)",
            yaxis_title="",
            showlegend=False,
            height=350,
            xaxis=dict(rangemode="tozero"),
            yaxis=dict(autorange="reversed"),
            margin=dict(l=30, r=100, t=20, b=50)
        )

        st.plotly_chart(
            fig_tempo,
            width="stretch"
        )
        
        st.divider()

        #qtde de avaliacoes realizadas

        st.subheader("Volume de processamento")

        from modelos import propostas

        total_candidatos = len(candidatos)
        total_propostas = len(propostas)

        comparacoes = eleicao["quantidade"] * (
            total_candidatos + (2 if houve_segundo_turno else 0)
        )

        avaliacoes = (
            eleicao["quantidade"] *
            (total_candidatos + (2 if houve_segundo_turno else 0)) *
            total_propostas
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Comparações eleitor-candidato",
            f"{comparacoes:,}".replace(",", ".")
        )

        col2.metric(
            "Avaliações de propostas",
            f"{avaliacoes:,}".replace(",", ".")
        )

        st.divider()

        #media da compatibilidade dos votos

        st.subheader("Comportamento dos agentes")

        compatibilidade_media = calcular_compatibilidade_media(resultado)

        st.metric(
            "Compatibilidade média dos votos no primeiro turno",
            f"{compatibilidade_media:.2%}"
        )

        st.progress(float(compatibilidade_media))

