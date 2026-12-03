# Canvas do Problema

> Documento de definição e rastreabilidade do projeto. Registra o contexto, a necessidade que motiva a análise, os objetivos, os critérios de sucesso e as decisões esperadas a partir dos resultados.

**Equipe:** Projeto acadêmico · **Trilha:** Ciência de Dados aplicada à Saúde ·
**Versão:** 1.0 · **Data:** 03/12/2026

---

## 1 · Contexto de negócio

O projeto considera um cenário institucional hipotético de um hospital que atende pacientes com diabetes e dispõe de registros históricos de atendimentos hospitalares. A proposta utiliza a base pública Diabetes 130-US Hospitals for Years 1999–2008, que reúne informações demográficas, clínicas e assistenciais de 130 hospitais dos Estados Unidos.

A iniciativa busca utilizar técnicas de aprendizado não supervisionado para identificar perfis com características semelhantes, permitindo compreender melhor a heterogeneidade da população atendida e os diferentes padrões de utilização dos serviços hospitalares.

Quem decide o quê:

- **Direção Hospitalar:** reconhece a relevância institucional da análise e seus possíveis subsídios ao planejamento hospitalar.;
- **Gestão Assistencial:** utiliza os resultados para compreender os diferentes perfis da população atendida;
- **Equipe Multiprofissional de Saúde:** consulta e interpreta as características dos agrupamentos como informação complementar para discussões sobre organização do cuidado.
- **Gestão da Informação / Tecnologia: apoia a disponibilização e utilização da aplicação analítica.**

## 2 · A dor

A população de pacientes com diabetes apresenta características demográficas, clínicas e assistenciais heterogêneas. Entretanto, uma análise agregada da população pode não evidenciar diferenças entre os perfis de pacientes e seus padrões de utilização dos serviços hospitalares.

A necessidade identificada é desenvolver uma abordagem analítica que permita reconhecer essas diferenças, organizar os registros em agrupamentos interpretáveis e investigar como os grupos se distinguem quanto à utilização hospitalar e à ocorrência histórica de reinternação.

Quem sofre com isso:

- **Direção Hospitalar**, que precisa tomar decisões sobre planejamento e organização dos serviços sem uma visão suficientemente detalhada das características da população atendida e de seus padrões históricos de utilização hospitalar;
- **Gestão Assistencial**, que precisa planejar e organizar o cuidado de uma população heterogênea sem dispor de uma visão sistematizada dos diferentes perfis de pacientes atendidos;
- **Equipe Multiprofissional de Saúde**, que precisa compreender as diferenças entre os perfis clínicos e os padrões de utilização dos serviços hospitalares, mas dispõe de informações que nem sempre evidenciam essas particularidades.
## 3 · Objetivo de negócio

Compreender melhor a população atendida pelos hospitais e gerar subsídios para o planejamento assistencial.

> Não é "fazer um K-Means". É decidir de que forma a empresa pode planejar seu atendimento.

## 4 · Critério de sucesso do negócio

| Critério | Meta |
|:---|:---|
| Perfis da população atendida identificados e caracterizados | Todos os agrupamentos selecionados devem possuir descrição compreensível de suas características demográficas, clínicas e assistenciais |
| Padrões de utilização hospitalar compreendidos | Apresentar e comparar os padrões de utilização dos serviços entre os perfis identificados |
| Reinternações históricas contextualizadas | Apresentar a distribuição das reinternações entre os perfis, permitindo identificar possíveis diferenças entre os grupos |
| Informações disponibilizadas à gestão e à equipe assistencial | Disponibilizar uma aplicação interativa que permita consultar e comparar os perfis identificados |
| Resultados interpretáveis para apoiar discussões institucionais | Apresentar agrupamentos com características suficientemente distintas e compreensíveis para subsidiar discussões sobre a população atendida e a organização do cuidado |

## 5 · Meta de mineração

**Agrupamento (segmentação)** como tarefa principal de mineração de dados, utilizando técnicas de aprendizado não supervisionado para identificar perfis de pacientes com características demográficas, clínicas e assistenciais semelhantes.

A análise buscará caracterizar os agrupamentos identificados e investigar diferenças entre eles nos padrões históricos de utilização dos serviços hospitalares.

A variável **situação de reinternação** será utilizada como informação externa para caracterizar e comparar os agrupamentos, não como variável de entrada do modelo.

**Não é um projeto de previsão ou classificação.** O objetivo não é prever a reinternação de um paciente, mas identificar e compreender perfis distintos na população analisada.

## 6 · Critério de sucesso técnico

| Critério | Valor | Peso |
|:---|:---|:---|
| Número de agrupamentos | **definido via avaliação comparativa (qualidade e interpretabilidade)** | crítico |
| Qualidade da separação dos grupos | **avaliada por métricas como Silhouette Score (sem mínimo arbitrário)** | crítico |
| Coerência dos agrupamentos | **características demográficas, clínicas e assistenciais interpretáveis** | crítico |
| Distribuição dos registros | **evitar grupos excessivamente pequenos ou concentrados** em validação cruzada | crítico |
| Estabilidade dos agrupamentos | **consistência diante de variações nos dados e na modelagem** | não crítico |
| Atribuição de novos registros | **classificação via modelo treinado e pré-processamento (se implementada)** | não crítico |

Um critério crítico reprovado barra a implantação. São os valores que o notebook
`05-avaliacao` aplica (meta 1.1).

**<span style="color: red;">Algumas decisões importantes</span>**

Há três pontos que precisamos considerar antes de fechar essa seção:

1. Silhouette Score: é uma métrica útil, mas seu valor depende da estrutura dos dados e da representação utilizada. Não recomendo estabelecer agora um limite de 0,25 sem antes observar os resultados.

2. Tamanho dos grupos: não precisamos exigir que todos tenham pelo menos 10% da população. Um grupo menor pode representar um perfil relevante. O problema seria produzir um agrupamento tão pequeno que não permita interpretação consistente.

3. Atribuição de novos registros: é uma funcionalidade prevista para a aplicação, mas não deve ser confundida com a qualidade da segmentação. Um modelo pode produzir bons agrupamentos e ainda assim exigir adaptações para atribuir novos casos.

Minha recomendação: manter essa estrutura como versão preliminar. Quando chegarmos à modelagem, poderemos estabelecer valores concretos para as métricas, justificar os limites e registrar quais critérios serão efetivamente utilizados para selecionar o modelo final.

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

## 7 · Entidade de análise

**<span style="color: red;">Algumas decisões importantes - Registro provisório</span>**

Temos duas possibilidades:

- Um atendimento hospitalar: cada linha representa um episódio de atendimento. Um mesmo paciente pode aparecer em várias linhas, inclusive com características e padrões de utilização diferentes.
- Um paciente: cada entidade representa uma pessoa. Nesse caso, seria necessário consolidar os diferentes atendimentos de cada paciente, definindo regras para agregar suas características clínicas e assistenciais.

**Em definição: atendimento hospitalar ou paciente com diabetes.**

A base Diabetes 130-US Hospitals contém 101.766 registros de atendimentos hospitalares, correspondentes a 71.518 pacientes distintos. Portanto, uma mesma pessoa pode estar representada em mais de uma linha da base.

A escolha da entidade de análise determinará a interpretação dos agrupamentos:

- **Atendimento hospitalar:** cada linha representa um episódio de atendimento. A segmentação identificará perfis de atendimentos, permitindo que um mesmo paciente esteja associado a diferentes agrupamentos em episódios distintos.
- **Paciente:** cada entidade representa uma pessoa, exigindo a consolidação de seus múltiplos atendimentos em um único registro, mediante critérios de agregação das características demográficas, clínicas e assistenciais.

A decisão deverá considerar a finalidade analítica do projeto, a preservação das informações relevantes e a viabilidade de estabelecer regras consistentes de consolidação.

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

## 8 · Fonte e volume dos dados

| Item | Valor |
|:---|:---|
| Origem | UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008 |
| Autoria / referência | Strack et al. (2014), estudo publicado no *BioMed Research International* |
| Acesso | Repositório público UCI Machine Learning Repository, com download dos arquivos da base |
| Volume | 101.766 registros de atendimentos × 50 variáveis originais |
| Pacientes distintos | 71.518 |
| Instituições | 130 hospitais dos Estados Unidos |
| Período | 1999 a 2008 |
| Formato principal | Arquivo CSV (`diabetic_data.csv`) |
| Permissões | Base disponibilizada publicamente para pesquisa e atividades acadêmicas, conforme os termos de uso e a licença informados pelo repositório |
| Dados pessoais | Contém identificadores codificados de pacientes e atendimentos (`patient_nbr` e `encounter_id`), sem identificação nominal direta |

**Fonte:** [UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes+130+us+hospitals+for+years+1999+2008).

## 9 · Perguntas orientadas a dados (SMART)

**<span style="color: red;">Como o professor escreveu no documento dele: </span>**

1. **Quais perfis de pacientes podem ser identificados** entre os imóveis da carteira quando se
   consideram porte, configuração, padrão construtivo e idade, com no máximo 5 grupos?
   → *Resposta: **3**, pelo mini batch k-means — com silhueta de 0,102, abaixo da
   meta de 0,25: a carteira se divide em faixas contínuas, não em grupos isolados.*
   [A escolha do modelo](../modelagem.md#a-escolha-do-modelo)

2. **Qual grupo concentra mais de 40% da receita** transacionada no período de 2006 a
   2010?
   → *Resposta: **Segmento A, com 50,8% do valor de venda** e 37,8% dos imóveis.*
   [Leitura de negócio](../avaliacao.md#quanto-vale-cada-segmento)

3. **Quais combinações de até três atributos construtivos** ocorrem juntas com
   frequência, e quais delas valem apenas dentro de um grupo específico?
   → *Resposta parcial: o notebook 04-3 encontrou **23.403 regras** com suporte ≥ 15%,
   confiança ≥ 60% e lift ≥ 1,20 na carteira inteira. O cruzamento com os segmentos
   não foi feito.* [Regras de associação](../modelagem.md#regras-de-associacao)

4. **Que percentual dos imóveis é classificado como ruído** por um DBSCAN calibrado
   pela curva k-distância, e qual é o perfil desses imóveis?
   → *Resposta: **nenhuma configuração foi admitida**. A de maior silhueta deixa 83,1%
   da carteira como ruído.* [DBSCAN](../modelagem.md#por-que-dbscan-e-mean-shift-falharam)

5. **A segmentação é distinguível de uma faixa de preço?**
   → *Resposta: **não foi medido na cadeia atual.** A avaliação mede o oposto — que o
   preço difere entre os segmentos (1,84×) —, e o preço mediano cai na mesma ordem de
   A a C. Se os segmentos são mais que uma faixa de preço continua em aberto.*
   [Confronto](../avaliacao.md#a-segmentacao-e-uma-tabela-de-preco-disfarcada)

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

## 9 · Perguntas orientadas a dados (SMART)

1. **Quais perfis de pacientes podem ser identificados** a partir de suas características demográficas, clínicas e assistenciais, utilizando técnicas de agrupamento?
   → *Resposta: a ser obtida na etapa de modelagem, mediante comparação de diferentes configurações e algoritmos de agrupamento.*

2. **Quais características distinguem os agrupamentos identificados?**
   → *Resposta: será construída a partir da caracterização dos grupos, considerando variáveis demográficas, condições clínicas, medicamentos, procedimentos e utilização dos serviços hospitalares.*

3. **Como os padrões de utilização dos serviços hospitalares variam entre os agrupamentos?**
   → *Resposta: será investigada por meio da comparação de indicadores como tempo de internação, quantidade de procedimentos, medicamentos e atendimentos anteriores.*

4. **A ocorrência histórica de reinternação apresenta diferenças entre os agrupamentos?**
   → *Resposta: será investigada pela comparação da distribuição da situação de reinternação entre os grupos, utilizando essa variável como informação externa à modelagem.*

5. **Os agrupamentos apresentam qualidade e interpretabilidade suficientes para subsidiar a compreensão dos perfis identificados?**
   → *Resposta: será avaliada por métricas de qualidade do agrupamento, análise da distribuição dos registros e interpretação das características de cada grupo.*

As respostas serão documentadas nas etapas de modelagem e avaliação, com referência aos procedimentos e resultados correspondentes.

## 10 · Restrições e riscos

| Tipo | Descrição |
|:---|:---|
| **Temporal** | A base reúne atendimentos realizados entre 1999 e 2008, não representando necessariamente as práticas assistenciais, tecnologias e características atuais dos serviços de saúde. |
| **Geográfica** | Os dados são provenientes de 130 hospitais dos Estados Unidos, limitando a generalização dos resultados para outras realidades, especialmente o contexto brasileiro. |
| **Qualidade dos dados** | A base apresenta valores ausentes e registros com marcadores de ausência representados por `?`, exigindo tratamento adequado antes da modelagem. |
| **Representatividade** | A disponibilidade de informações clínicas e assistenciais varia entre os registros, podendo influenciar a caracterização dos agrupamentos. |
| **Metodológica** | A escolha entre paciente e atendimento hospitalar como unidade de análise altera a interpretação dos agrupamentos e exige critérios consistentes de tratamento dos registros. |
| **Metodológica** | A heterogeneidade das variáveis, suas escalas e distribuições pode afetar o desempenho dos algoritmos de agrupamento e exigir procedimentos específicos de transformação e padronização. |
| **Ética e privacidade** | A base contém identificadores codificados de pacientes e atendimentos. Embora não apresente identificação nominal direta, esses campos devem ser excluídos da modelagem e tratados com cuidado. |
| **Escopo** | Os agrupamentos representam padrões identificados nos dados históricos e não constituem diagnósticos, classificações clínicas de risco ou recomendações individuais de tratamento. |
| **Aplicabilidade** | Os resultados têm finalidade acadêmica e exploratória, não devendo ser utilizados isoladamente para orientar decisões clínicas ou operacionais em hospitais reais. |

**<span style="color: red;">Como o professor escreveu no documento dele: </span>**

## 11 · Ação esperada por grupo

Para cada linha de produto encontrada, a diretoria decidirá:

1. **política de precificação** (por giro ou por margem);
2. **teto de investimento em reforma**, como percentual do valor de avaliação;
3. **canal de venda** (digital, corretagem tradicional, corretagem dedicada,
   investidor);
4. **métrica de acompanhamento**, com meta.

> Se a resposta a "que decisão será tomada com o resultado" fosse "nenhuma", o projeto
> não deveria existir.

As ações por segmento ainda não foram definidas: os três segmentos têm perfil, mas não
política — ver [Os três segmentos](../modelagem.md#os-tres-segmentos).

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

## 11 · Ação esperada por grupo

Para cada perfil de pacientes identificado, a gestão e a equipe assistencial poderão:

1. **Caracterizar as necessidades e particularidades do grupo**, considerando suas características demográficas, clínicas e assistenciais;
2. **Analisar os padrões de utilização dos serviços hospitalares**, identificando diferenças relacionadas a procedimentos, medicamentos, tempo de internação e atendimentos anteriores;
3. **Examinar a ocorrência histórica de reinternações**, verificando possíveis diferenças entre os agrupamentos;
4. **Subsidiar discussões sobre a organização do cuidado**, considerando as características e os padrões identificados em cada grupo;
5. **Acompanhar os perfis por meio da aplicação interativa**, permitindo consultar e comparar as informações produzidas pela análise.

> Se os agrupamentos não oferecerem informações que ampliem a compreensão da população atendida ou não puderem subsidiar nenhuma discussão sobre a organização dos serviços, sua utilidade institucional será limitada.

As ações institucionais decorrentes dos agrupamentos ainda não estão definidas. O projeto pretende fornecer informações para apoiar essas discussões, não estabelecer previamente condutas clínicas ou políticas assistenciais específicas.

---

## Revisões do Canvas

| Encontro | O que mudou | Motivo |
|:-:|:---|:---|
| 1 | Versão inicial | — |
| 2 | Acrescentado o critério de **estabilidade ARI ≥ 0,75** | A silhueta sozinha não distingue estrutura real de artefato da amostra |
| 3 | Acrescentado o critério **ARI contra preço < 0,40** | Surgiu a dúvida sobre a segmentação ser uma faixa de preço disfarçada |
| 4 | Meta de regras revista de "suporte ≥ 5%" para **"≥ 10%"** | A 5% o resultado foi de 6.274 regras, volume que nenhuma área comercial lê |
| 5 | Nenhuma | — |
| 6 | Critérios técnicos substituídos pelos da meta 1.1 do notebook 05: menor segmento ≥ **10%**, razão de preço ≥ **1,3**, acurácia ≥ **85%**, silhueta ≥ **0,25** (não crítico) | A cadeia atual mede operabilidade e uso no dia a dia; estabilidade por reamostragem e ARI contra o preço deixaram de ser medidos |

Um Canvas que não muda entre encontros é sinal de que ninguém o consultou.


## Revisões do Canvas

| Encontro | O que mudou | Motivo |
|:-:|:---|:---|
| 1 | Versão inicial do Canvas | — |

Um Canvas que não muda entre encontros é sinal de que ninguém o consultou.

