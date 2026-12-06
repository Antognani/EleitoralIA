# EleitoralIA
Projeto de IA de simulação de ambiente eleitoral com sistema de agentes autônomos.

## Sobre
O EleitoralIA é um simulador de eleições presidenciais com uma população artificial de eleitores. A proposta é representar cada eleitor como um agente que possui opiniões próprias sobre alguns temas políticos e atribui diferentes níveis de importância a cada um deles.

A partir dessas informações, cada eleitor avalia as propostas de quatro candidatos fictícios e escolhe aquele que considera mais compatível com suas preferências. Depois, o sistema reúne os votos individuais e apresenta o resultado da eleição.

O objetivo do projeto é colocar em prática conceitos de Inteligência Artificial vistos na disciplina, principalmente agentes inteligentes, sistemas multiagente, funções de utilidade e tomada de decisão. O simulador não pretende prever uma eleição real. Ele é um experimento simplificado para observar como decisões individuais podem produzir um resultado coletivo.

## Como a simulação representa os eleitores

Cada eleitor possui:

- um perfil inicial, usado para orientar a geração de suas características;
- uma preferência para cada proposta, com valores de 0 a 100;
- um peso para cada proposta, indicando sua importância na decisão de voto.

Os pesos são normalizados para que sua soma seja igual a 1, logo a decisão não depende apenas de o eleitor concordar ou discordar de uma proposta, também depende da importância que ele atribui àquele assunto.

Os perfis são apenas pontos de partida para gerar a população. Eleitores do mesmo perfil podem ter pequenas diferenças nas preferências e nos pesos, isso evita que todos os integrantes de um perfil sejam cópias uns dos outros.

### Propostas consideradas

A versão atual do projeto trabalha com seis propostas:

| Nome | Tema representado |
|---|---|
| `privatizar_estatais` | Privatização de empresas estatais |
| `casamento_gay` | Casamento entre pessoas do mesmo sexo |
| `proibir_aborto` | Proibição do aborto |
| `porte_armas` | Flexibilização do porte de armas |
| `programas_sociais` | Ampliação de programas sociais |
| `liberar_maconha` | Legalização da maconha |

Para manter os cálculos coerentes, os valores de 0 a 100 devem seguir a mesma convenção para eleitores e candidatos. A interpretação adotada no simulador é: **0 representa oposição à proposta e 100 representa apoio à proposta**. Por exemplo, em `proibir_aborto`, um valor alto representa maior apoio à proibição; em `liberar_maconha`, um valor alto representa maior apoio à legalização.

## Como os candidatos são representados

O sistema utiliza quatro candidatos fictícios, e cada um possui um valor de 0 a 100 para cada uma das seis propostas, seguindo a mesma escala usada para os eleitores.

Os candidatos são armazenados em um dicionário, e o nome identifica o candidato, e dentro dele outro dicionário guarda os valores de suas propostas, assim podemos consultar ou alterar uma proposta sem precisar mudar a lógica de cálculo.

Os candidatos e suas propostas são dados de entrada da simulação, eles não possuem comportamento próprio nesta primeira versão pois quem avalia as propostas e toma a decisão é o agente eleitor.

## Como funciona a decisão de voto

A decisão é feita em duas partes: primeiro o agente calcula a compatibilidade com cada candidato; depois escolhe o candidato com a maior utilidade.

### Função de utilidade

A compatibilidade é calculada pela fórmula:

\[
U(e,c) = \sum_i w_i \times \left(1 - \frac{|x_i-y_i|}{100}\right)
\]

Nessa fórmula:

- `U(e,c)` é a utilidade do candidato `c` para o eleitor `e`;
- `w_i` é o peso que o eleitor atribui à proposta `i`;
- `x_i` é a preferência do eleitor naquela proposta;
- `y_i` é o valor da proposta do candidato.

A diferença absoluta entre a preferência e a proposta é convertida em um nível de compatibilidade, e quanto menor a diferença, maior a compatibilidade. Em seguida, esse resultado é multiplicado pelo peso da proposta, e no final, as contribuições das seis propostas são somadas. Como os pesos somam 1 e cada compatibilidade fica entre 0 e 1, a utilidade final também fica entre 0 e 1.

### Estratégia inicial dos agentes

Usaremos a maximização de utilidade: o agente avalia os quatro candidatos e vota naquele que apresentar o maior resultado.

## Arquitetura dos arquivos

O projeto está sendo dividido em módulos para que cada parte tenha uma responsabilidade específica. A ideia é evitar que toda a lógica fique concentrada em um único arquivo.

| Arquivo ou pasta | Responsabilidade |
|---|---|
| `modelos.py` | Guarda a lista `propostas` e os dados dos quatro candidatos. É a referência comum para os outros módulos. |
| `populacao.py` | Define os perfis iniciais e cria os eleitores. Também aplica pequenas variações aleatórias e normaliza os pesos. |
| `utilidade.py` | Calcula a compatibilidade entre um eleitor e um candidato usando a função de utilidade. |
| `agentes.py` | Reúne a avaliação dos candidatos e a regra usada pelo eleitor para escolher seu voto. |
| `simulacao.py` | Integra a população e os agentes, executa a votação e reúne os votos da eleição. |
| `metricas.py` | Organiza os resultados em quantidades, percentuais e indicadores para análise. |
| `app.py` | Será o ponto de entrada da interface web, permitindo configurar e executar a simulação. |
| `tests/` | Testes simples para conferir se as funções principais estão retornando resultados válidos. |
| `requirements.txt` | Lista as bibliotecas externas necessárias para executar a aplicação. |

### Situação do desenvolvimento

Até este momento, a estrutura de dados dos candidatos, a geração da população e o cálculo de utilidade já foram trabalhados nos arquivos `modelos.py`, `populacao.py` e `utilidade.py`. O próximo passo é finalizar e testar a decisão dos agentes em `agentes.py`. Os módulos de simulação, métricas e interface serão construídos depois que essa parte estiver funcionando.

## TO DO:

### 1. Cadastrar propostas e candidatos — `modelos.py`

Primeiro, são definidas as seis propostas utilizadas pelo sistema e as posições dos quatro candidatos em cada uma delas. É importante que todos os candidatos tenham valores para as mesmas propostas, pois a função de utilidade vai percorrer essa lista para fazer as comparações.

### 2. Gerar a população — `populacao.py`

O módulo começa definindo alguns perfis de referência, e cada perfil contém preferências e pesos para as seis propostas.

A função de geração recebe a quantidade de eleitores que deve ser criada e, quando informada, uma distribuição de perfis. Essa distribuição funciona como proporção: por exemplo, um peso maior para determinado perfil aumenta a chance de ele ser escolhido durante a geração, mas não garante uma quantidade exata de eleitores daquele grupo.

Para cada pessoa gerada, o programa escolhe um perfil, varia um pouco seus valores e ajusta os pesos para que a soma continue igual a 1. O resultado é uma lista de eleitores que compartilham características gerais, mas não são idênticos.

### 3. Calcular compatibilidade — `utilidade.py`

A função de utilidade recebe um eleitor e um candidato. Para cada proposta, compara a preferência do eleitor com o valor apresentado pelo candidato, calcula a compatibilidade e aplica o peso correspondente. A soma dessas parcelas é a nota final do candidato para aquele eleitor.

Essa função deve ser independente da eleição completa. Assim, pode ser testada com um único eleitor e um único candidato antes de ser usada pelos agentes.

### 4. Implementar os agentes — `agentes.py`

O agente recebe os dados de um eleitor e consulta os candidatos cadastrados em `modelos.py`. Para cada candidato, chama a função de utilidade e guarda o resultado.

Depois, compara as notas e escolhe a maior. O módulo deve devolver tanto as compatibilidades calculadas quanto o candidato escolhido, pois essas informações poderão ser usadas mais tarde para apresentar os resultados e calcular indicadores.

Se dois candidatos tiverem exatamente a mesma utilidade, a primeira versão pode manter a ordem em que eles aparecem no dicionário de candidatos. Essa regra simples deve ser conhecida pela equipe e pode ser revista caso seja necessário.

### 5. Executar a eleição — `simulacao.py`

Com os módulos anteriores funcionando, a simulação poderá percorrer a população. Para cada eleitor, o programa chama a função de decisão, registra o candidato escolhido e passa ao próximo agente.

Ao final, a função de simulação reúne os votos recebidos por cada candidato e devolve os dados necessários para a etapa de métricas. A lógica de geração de eleitores e a lógica de decisão não devem ser reescritas aqui: o módulo apenas coordena as funções já implementadas.

### 6. Calcular e apresentar indicadores — `metricas.py`

A partir dos votos registrados, serão calculados:

- quantidade de votos de cada candidato;
- percentual de votos de cada candidato;
- candidato vencedor;
- compatibilidade média dos eleitores com os candidatos escolhidos;
- distribuição dos votos por perfil de eleitor.

Os indicadores ajudam a entender não apenas quem venceu, mas também como a composição da população influenciou o resultado.

### 7. Criar a interface — `app.py`

Depois que a simulação funcionar pelo terminal, será criada uma interface simples com Streamlit. A interface deverá permitir configurar a quantidade de eleitores, ajustar a distribuição dos perfis, visualizar ou alterar as propostas dos candidatos e executar a eleição.

Os resultados poderão ser apresentados em tabelas, indicadores e gráficos. A interface não deve conter os cálculos principais: ela chama as funções dos outros módulos e mostra os resultados que eles retornam.

### 8. Testar e comparar cenários

Com a primeira versão funcionando, serão realizados testes para conferir os cálculos e experimentos para observar como mudanças nos dados afetam a eleição. Alguns cenários possíveis são:

1. **Mudar a distribuição dos perfis:** aumentar ou diminuir a participação de um perfil e observar a mudança nos votos.
2. **Alterar uma proposta de candidato:** modificar o valor de uma das seis propostas e observar quais eleitores passam a considerá-lo mais compatível.
3. **Alterar a quantidade de eleitores:** executar a simulação com populações de tamanhos diferentes.
4. **Repetir uma configuração:** executar mais de uma vez com os mesmos parâmetros gerais e observar diferenças causadas pelas variações aleatórias na população.

Os experimentos devem ser registrados com a configuração utilizada e os resultados obtidos. Isso permite explicar o que foi alterado e por que o resultado pode ter mudado.

## Tecnologias

Python
Bibliotecas: random, numpy, streamlit, matplotlib.

## Execução durante o desenvolvimento

Os módulos podem ser testados individualmente pelo terminal do VS Code, com o ambiente virtual do projeto ativado. Por exemplo, depois de implementar a geração da população, é possível importar `gerar_populacao` e conferir a quantidade de eleitores criada e a soma dos pesos de um deles.

A aplicação completa será executada por meio do `app.py` quando a interface estiver pronta, já as instruções de instalação das bibliotecas serão adicionadas ao `requirements.txt` conforme elas forem realmente utilizadas.
