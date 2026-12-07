# Eleitoral.IA

Simulador de eleições presidenciais com uma população artificial de eleitores-agentes. O projeto demonstra como decisões individuais baseadas em preferências e pesos podem produzir um resultado coletivo. Os candidatos e os dados são fictícios: a simulação não prevê nem representa uma eleição real.

## Objetivo e método de IA

O objetivo é explorar conceitos de agentes inteligentes, sistemas multiagente e tomada de decisão por utilidade. Cada eleitor é representado por um agente que avalia as propostas dos candidatos e vota naquele que apresenta maior compatibilidade com suas preferências.

O projeto não treina um modelo de aprendizado de máquina. A decisão é baseada em uma função de utilidade ponderada:

\[
U(e,c) = \sum_i w_i \left(1 - \frac{|x_i-y_i|}{100}\right)
\]

Em que `w_i` é a importância que o eleitor atribui ao tema, `x_i` é sua preferência e `y_i` é o valor da proposta do candidato. Preferências e propostas usam a escala de 0 a 100; os pesos de cada eleitor são normalizados para somar 1. Assim, a utilidade fica entre 0 e 1, e o agente escolhe o candidato com a maior utilidade.

## Modelagem PEAS do agente eleitor

| Elemento | Descrição |
|---|---|
| **P — Medida de desempenho** | Utilidade/compatibilidade entre as preferências do eleitor e as propostas do candidato escolhido. No resultado coletivo, a aplicação também apresenta votos, percentuais e compatibilidade média. |
| **E — Ambiente** | Eleição simulada com eleitores artificiais agrupados em perfis, cinco candidatos fictícios e seis temas. Há primeiro turno e, se nenhum candidato obtiver maioria absoluta, segundo turno entre os dois mais votados. |
| **A — Atuadores** | Registrar um voto para um candidato no turno atual. Quando há segundo turno, o agente avalia novamente os dois finalistas e registra outro voto. |
| **S — Sensores** | Acessar as preferências e os pesos do próprio eleitor, além dos valores das propostas de cada candidato para os seis temas. |

Os agentes eleitores tomam decisões individualmente; a soma dos votos forma o resultado coletivo. Os candidatos são dados de entrada e não possuem agentes ou estratégia própria nesta versão.

## Dados e regras da simulação

Cada eleitor recebe um perfil inicial, preferências por tema e pesos que indicam a importância relativa de cada tema. Os perfis são pontos de partida: a geração aplica variações aleatórias às preferências e aos pesos. A distribuição configurada na interface funciona como pesos relativos para o sorteio dos perfis, não como cotas exatas.

Os seis temas são:

| Chave | Tema |
|---|---|
| `privatizar_estatais` | Privatização de empresas estatais |
| `casamento_gay` | Casamento entre pessoas do mesmo sexo |
| `proibir_aborto` | Proibição do aborto |
| `porte_armas` | Flexibilização do porte de armas |
| `programas_sociais` | Ampliação de programas sociais |
| `liberar_maconha` | Legalização da maconha |

Os valores de eleitores e candidatos seguem a convenção **0 = oposição** e **100 = apoio** à proposta indicada. Por exemplo, em `proibir_aborto`, um valor alto representa maior apoio à proibição.

No primeiro turno, cada eleitor escolhe entre todos os candidatos. Se um candidato obtiver maioria absoluta (mais da metade dos votos), ele é eleito sem segundo turno. Caso contrário, os dois mais votados avançam e a população inteira vota novamente entre os finalistas. Empates na vaga do segundo turno ou no segundo turno são decididos por sorteio.

## Arquitetura

| Arquivo | Responsabilidade |
|---|---|
| `modelos.py` | Define os seis temas e os dados dos cinco candidatos. |
| `populacao.py` | Define perfis e gera eleitores artificiais com preferências e pesos variados. |
| `utilidade.py` | Calcula a compatibilidade ponderada entre eleitor e candidato. |
| `agentes.py` | Avalia os candidatos e decide o voto de cada eleitor. |
| `simulacao.py` | Executa os turnos, contabiliza votos, verifica a maioria absoluta e sorteia os empates. |
| `metricas.py` | Calcula percentuais, compatibilidade média e distribuição de votos por perfil. |
| `app.py` | Implementa a interface interativa e apresenta os resultados e indicadores. |
| `requirements.txt` | Lista as dependências Python da aplicação. |
| `tests/` | Testes automatizados (pytest), um arquivo por módulo. |

## Como executar

Requisitos: Python 3.11 ou superior e `pip` instalados.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

No Windows, ative o ambiente virtual com `.venv\Scripts\activate` em vez de `source .venv/bin/activate`.

Para rodar os testes automatizados, execute `pytest` na raiz do projeto.

Na barra lateral da aplicação, configure a quantidade de eleitores e os pesos dos perfis; em seguida, selecione **Executar eleição**. A interface mostra os resultados do primeiro turno e, se necessário, do segundo turno, além de gráficos de votos, distribuição por perfil, propostas cadastradas e uma aba de desempenho. As propostas são exibidas para consulta, mas não são editáveis pela interface.

## Métricas exibidas

A aplicação apresenta contagens e percentuais de votos, vencedor, compatibilidade média, distribuição de votos por perfil e tempos medidos para geração da população e execução da eleição. Também estima o volume de processamento a partir da quantidade de eleitores, candidatos e temas.

Esses indicadores descrevem a execução da simulação; não são, por si só, testes de correção ou uma avaliação de desempenho em eleições reais.

## Limitações e melhorias possíveis

- A população e os perfis são artificiais, definidos manualmente, mas com base em pesquisas eleitorais e ideológicas da população brasileira;
- A aleatoriedade na geração da população e no desempate pode produzir resultados diferentes entre execuções;
- A decisão considera apenas a distância ponderada entre posições em temas, e não modela, por exemplo, abstenção, voto estratégico, persuasão, interação entre eleitores ou mudança de propostas dos candidatos, o que acontece muito (rs) em eleições reais (vide a ultima);
- O modelo trata as propostas como dimensões independentes e usa uma regra simplificada de dois turnos: vence no primeiro turno quem obtiver maioria absoluta; caso contrário, vence no segundo quem tiver mais votos;

Como próximos passos, podem ser adicionadas sementes configuráveis para reproduzir experimentos e cenários comparativos com diferentes distribuições de perfis e propostas.

## Tecnologias

Python, Streamlit, Pandas, Plotly e Pytest (testes). 
Obs: A biblioteca padrão `random` é usada para a geração estocástica da população e para o desempate, e `time` pra calcular os tempos e medir performance.
