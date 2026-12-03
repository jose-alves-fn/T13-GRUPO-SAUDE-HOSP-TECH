# Análise exploratória

Esta página apresenta o desenho da análise exploratória dos dados (EDA), as principais investigações realizadas, os resultados encontrados e as questões que orientam a preparação da base para a modelagem.

A exploração foi conduzida sobre o conjunto original **Diabetes 130-US Hospitals for Years 1999–2008**, buscando compreender a natureza das variáveis, suas distribuições, os valores ausentes, a presença de discrepantes e as relações entre características demográficas, clínicas e assistenciais.

A EDA constitui a etapa de compreensão dos dados do CRISP-DM e fornece subsídios para as decisões de preparação e seleção das variáveis que serão utilizadas no agrupamento.

## Mapa dos notebooks

| Notebook | Fase | Recorte | Saída principal |
|:---|:-:|:---|:---|
| `00-dicionario-dados` | 2.2 | Base original, 101.766 atendimentos × 50 variáveis | Dicionário de dados com descrição, classificação e escalas das variáveis |
| `01-analise-exploratoria` | 2.3 | Base original, 101.766 atendimentos × 50 variáveis | Análises univariadas, bivariadas e multivariadas; investigação de valores ausentes, discrepantes, correlações e associações entre variáveis |
| `02-ajustes-dados` | 3 | colunas selecionadas → base tratada | 2.927 imóveis × 90 colunas, sem nenhuma célula vazia |
| `03-preparacao` | 3 | base tratada | Base normalizada e codificada: 238 colunas, 236 no modelo |
| `04-0` a `04-3` | 4 | base pré-processada | Varredura de onze algoritmos, cotovelos, PCA/UMAP e regras de associação |
| `05-avaliacao` | 5 | segmentos do 04-0, com o preço aberto | Critérios de sucesso, cenários financeiros e próxima ação |
| `06-implantacao` | 6 | modelo do 04-0 | Classificação de imóveis novos, completados pelo imóvel mais parecido |
| `07_modelagem_bonus` | 4 | base curada do `invoke preparacao` | Pipeline com busca em grade; alimenta `app/app_imobiliario.py` (ver [Modelagem](modelagem.md#o-modelo-bonus)) |


O notebook `00-dicionario-dados` organiza as características das variáveis e estabelece referências para sua interpretação. O notebook `01-analise-exploratoria` utiliza essas informações para investigar a distribuição dos dados, identificar padrões e levantar questões relevantes para a preparação da base e a modelagem.

## Desenho da EDA

A exploração foi organizada em procedimentos complementares, buscando responder a diferentes questões sobre a estrutura e o comportamento dos dados.

| Etapa | Procedimento | O que investiga |
|:---|:---|:---|
| **1ª** Distribuição dos atributos | Classificação das variáveis, informações gerais da base e estatísticas descritivas | Que tipos de dados existem e como estão organizados? |
| **2ª** Análise univariada | Distribuições de frequência das variáveis nominais e medidas descritivas das variáveis discretas e ordinais | Como cada variável se distribui individualmente? |
| **3ª** Análise bivariada | Cruzamentos entre variáveis nominais e discretas, com comparação de medidas estatísticas | Como as características de um grupo se relacionam com variáveis numéricas de utilização dos serviços? |
| **4ª** Análise multivariada | Análise de correspondência entre variáveis categóricas | Que associações e estruturas podem ser observadas entre diferentes categorias? |
| **5ª** Valores ausentes | Identificação e quantificação de valores `NaN` e marcadores `?` | Onde estão as ausências e qual é sua magnitude? |
| **6ª** Valores discrepantes | Identificação de observações fora dos limites definidos pelo intervalo interquartil (IQR) | Existem valores extremos nas variáveis numéricas? |
| **7ª** Correlação e associação | Correlação de Spearman entre variáveis discretas e V de Cramér entre variáveis nominais | Quais variáveis apresentam relações ou possíveis redundâncias? |
| **8ª** Subsídios à preparação | Síntese dos resultados e identificação de características relevantes para o tratamento e a seleção de variáveis | Quais aspectos precisam ser considerados antes da modelagem? |

A análise foi desenvolvida considerando as diferentes naturezas das variáveis. Para as variáveis categóricas, foram utilizadas distribuições de frequência, cruzamentos e medidas de associação. Para as variáveis numéricas discretas, foram examinadas distribuições, medidas descritivas, discrepantes e correlações.

### O que cada etapa mostrou

#### 2ª · Análise univariada

A exploração univariada permitiu identificar diferenças importantes entre as variáveis demográficas, clínicas e assistenciais.

Entre os aspectos observados estão:

- A concentração de determinadas categorias em algumas variáveis nominais;
- A existência de categorias com frequências muito reduzidas;
- A presença de variáveis com pouca ou nenhuma variação;
- A concentração de valores em zero em variáveis relacionadas à utilização dos serviços hospitalares;
- A heterogeneidade das distribuições das variáveis discretas.

Esses resultados indicam que as variáveis não apresentam comportamentos homogêneos e que sua utilização na modelagem exige atenção às frequências, à variabilidade e à distribuição dos valores.

#### 3ª · Análise bivariada

Foram realizados cruzamentos entre variáveis nominais e discretas para investigar diferenças nas características dos atendimentos e nos padrões de utilização dos serviços hospitalares.

As análises permitiram observar como medidas como dias de internação, quantidade de procedimentos, medicamentos e atendimentos anteriores variam entre diferentes categorias demográficas, clínicas e administrativas.

Os resultados serviram como subsídio para compreender a heterogeneidade da população analisada e identificar relações que merecem atenção na preparação dos dados.

#### 4ª · Análise multivariada

Foi utilizada a **Análise de Correspondência (AC)** para investigar associações entre categorias de variáveis nominais.

A técnica permite representar graficamente as relações entre categorias, utilizando dimensões que sintetizam a estrutura de associação observada nos dados.

Nas análises realizadas, o cruzamento entre raça e faixa etária apresentou:

| Indicador | Resultado |
|:---|---:|
| Inércia do primeiro eixo | 97,63% |
| Inércia do segundo eixo | 1,43% |
| Inércia acumulada | 99,05% |

Embora a inércia acumulada seja elevada, a interpretação dos resultados deve considerar a distribuição das frequências e a presença de categorias com baixa ocorrência. Frequências esperadas reduzidas podem comprometer a estabilidade da interpretação de determinadas associações.

#### 5ª · Valores ausentes

A investigação dos valores ausentes identificou duas formas principais de representação: valores nulos (`NaN`) e marcadores textuais (`?`).

Entre os resultados de maior destaque:

| Variável | Representação | Ausências | Percentual |
|:---|:---:|---:|---:|
| `peso` | `?` | 98.569 | 96,86% |
| `resultado_maximo_glicemia` | `NaN` | 96.420 | 94,75% |
| `resultado_hemoglobina_glicada` | `NaN` | 84.748 | 83,28% |
| `especialidade_medica` | `?` | 49.949 | 49,08% |
| `codigo_fonte_pagadora` | `?` | 40.256 | 39,56% |
| `raca` | `?` | 2.273 | 2,23% |

A distinção entre `NaN` e `?` é importante porque esses registros precisam ser investigados considerando a semântica de cada variável. A ausência de informação pode representar situações diferentes, como não realização de um exame, informação não registrada ou característica não aplicável ao atendimento.

Portanto, a proporção de ausências, isoladamente, não determina se uma variável deve ser excluída. A decisão exige considerar sua relevância analítica e o significado dos registros ausentes.

#### 6ª · Valores discrepantes

A análise de valores discrepantes foi realizada nas variáveis discretas, utilizando o intervalo interquartil (IQR) como referência para identificar observações fora dos limites estatísticos.

Foram observadas distribuições assimétricas e concentrações de registros em valores baixos, especialmente nas variáveis relacionadas à utilização dos serviços hospitalares.

Também foram identificados valores elevados em algumas contagens, que precisam ser interpretados considerando a natureza dos atendimentos. Um valor extremo não representa necessariamente erro de registro ou observação inválida.

Outro aspecto observado foi a presença de variáveis com muitos valores iguais a zero. Nesses casos, os limites calculados pelo IQR precisam ser interpretados com cautela, pois podem não representar adequadamente a ocorrência de valores atípicos.

Os resultados dessa etapa serão considerados na preparação dos dados, evitando a exclusão ou transformação automática de observações sem justificativa.

#### 7ª · Correlação e associação

Foram utilizadas medidas distintas para investigar relações entre variáveis, considerando seus respectivos tipos.

**Correlação de Spearman**

A correlação de Spearman foi aplicada às variáveis discretas para investigar relações monotônicas entre as características dos atendimentos.

Entre as associações observadas, destacam-se:

| Par de variáveis | Correlação |
|:---|---:|
| Dias de internação × quantidade de medicamentos | 0,47 |
| Dias de internação × quantidade de procedimentos laboratoriais | 0,34 |
| Quantidade de procedimentos × quantidade de medicamentos | 0,35 |

Os resultados indicam associações positivas entre essas variáveis, mas não demonstram, por si só, redundância suficiente para justificar a exclusão de alguma delas.

**V de Cramér**

Para as variáveis nominais, foi utilizado o V de Cramér, medida de associação baseada no teste qui-quadrado.

Entre os resultados encontrados:

| Par de variáveis | V de Cramér |
|:---|---:|
| Uso de medicamentos × alteração da medicação | 0,506 |
| Tipo de admissão × origem da admissão | 0,343 |

Essas associações indicam relações entre determinadas características dos atendimentos. Sua interpretação deve considerar também as frequências das categorias e as condições de aplicação dos testes estatísticos.

## Escolhas metodológicas e implicações para a preparação

A análise exploratória permitiu identificar características da base que precisam ser consideradas antes da modelagem. As decisões definitivas de tratamento ainda serão documentadas na etapa de preparação dos dados.

Entre os principais pontos identificados estão:

- **Diferenciar valores ausentes de marcadores `?`** — porque as duas representações podem ter significados distintos e não devem ser tratadas automaticamente da mesma maneira.
- **Investigar a semântica das ausências** — porque a falta de informação pode estar relacionada à não realização de um procedimento, à ausência de registro ou à não aplicabilidade de determinada característica.
- **Avaliar variáveis com baixa variabilidade** — porque atributos constantes ou com concentração muito elevada em uma única categoria podem acrescentar pouca informação ao agrupamento.
- **Avaliar categorias raras** — porque frequências muito reduzidas podem dificultar a codificação e a interpretação dos agrupamentos.
- **Considerar a distribuição das variáveis discretas** — porque a concentração de valores em zero e a presença de assimetria podem influenciar a transformação e a padronização dos dados.
- **Investigar associações entre variáveis** — porque características relacionadas podem representar informações parcialmente sobrepostas e influenciar o peso de determinados aspectos na modelagem.
- **Preservar a variável de reinternação fora da entrada do modelo** — porque seu papel no projeto é caracterizar e comparar os agrupamentos após sua identificação, e não orientar a formação dos grupos.

!!! note "A unidade de análise permanece em definição"

    A base contém 101.766 atendimentos correspondentes a 71.518 pacientes distintos. A escolha entre atendimento hospitalar e paciente como entidade de análise interfere diretamente na preparação dos dados.

    Caso a unidade seja o atendimento, cada registro será tratado como uma observação. Caso seja o paciente, será necessário estabelecer critérios de consolidação das informações de seus múltiplos atendimentos.

    Essa decisão deverá ser considerada antes da definição definitiva das transformações e da estrutura da base utilizada na modelagem.

## Coleção de insights

Os resultados da EDA foram reunidos em um conjunto de insights para registrar os principais achados e orientar as decisões das etapas seguintes.

Entre os pontos identificados estão:

| Tema | Insight | Implicação para o projeto |
|:---|:---|:---|
| Unidade de análise | A base possui mais atendimentos do que pacientes distintos | Definir se o agrupamento será realizado por atendimento ou paciente |
| Identificadores | A base contém identificadores codificados de pacientes e atendimentos | Não utilizar esses campos como características de entrada do modelo |
| Valores ausentes | Algumas variáveis apresentam proporções muito elevadas de ausência | Avaliar a relevância e a viabilidade de utilização dessas variáveis |
| Marcadores de ausência | O símbolo `?` e os valores `NaN` aparecem em diferentes variáveis | Investigar e tratar cada situação conforme seu significado |
| Variabilidade | Existem variáveis com categorias constantes ou pouco frequentes | Avaliar sua contribuição para a segmentação |
| Distribuição | Algumas variáveis discretas apresentam concentração de valores em zero | Considerar as distribuições na escolha das transformações |
| Correlação | Algumas variáveis discretas apresentam associações positivas | Avaliar possíveis sobreposições de informação |
| Associação categórica | Foram identificadas associações entre características dos atendimentos | Considerar essas relações na interpretação da estrutura dos dados |
| Reinternação | A variável de situação de reinternação está disponível na base | Utilizá-la na caracterização externa dos agrupamentos |

Os insights não representam decisões automáticas de exclusão ou transformação. Eles constituem evidências que deverão ser consideradas em conjunto com os objetivos da mineração e os critérios de sucesso técnico.

## Limites da exploração

A análise exploratória permite compreender a estrutura dos dados e identificar relações entre variáveis, mas não permite antecipar os resultados da segmentação.

As associações observadas entre características dos atendimentos não demonstram, por si só, a existência de agrupamentos naturais ou perfis bem definidos. Essa questão deverá ser investigada por meio dos algoritmos de aprendizado não supervisionado e da avaliação dos resultados.

Da mesma forma, as diferenças observadas nas distribuições das variáveis não permitem afirmar que os agrupamentos apresentarão diferenças relevantes na ocorrência de reinternação.

A exploração também não resolve automaticamente a escolha da entidade de análise, o tratamento definitivo dos valores ausentes ou a seleção das variáveis. Essas decisões serão aprofundadas na etapa de preparação.

## Reprodução e armazenamento dos resultados

A exploração foi realizada em notebooks Python, utilizando bibliotecas de análise e visualização de dados.

A leitura da base original e dos materiais auxiliares é realizada a partir dos arquivos armazenados nos diretórios `data/raw/` e `data/processed/`.

As tabelas e os resultados intermediários são utilizados como evidências para documentar os achados da exploração e orientar a preparação dos dados.

Os caminhos definitivos das figuras, tabelas e notebooks serão registrados nesta página conforme a organização final dos artefatos do projeto.