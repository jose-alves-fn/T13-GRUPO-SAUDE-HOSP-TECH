# Entendimento de negócio

**CRISP-DM — Fase 1**. Compreender os objetivos e requisitos do projeto sob a perspectiva do negócio, definindo o problema, os resultados esperados e os critérios que orientarão o desenvolvimento da solução antes da modelagem.

## A situação-problema

!!! quote "Cenário institucional hipotético — Gestão Assistencial"

Atendemos pessoas com diabetes e dispomos de registros históricos de seus atendimentos hospitalares. Esses registros contêm informações demográficas, clínicas e assistenciais, como diagnósticos, medicamentos, procedimentos, duração das internações e ocorrência de reinternações.

Entretanto, essas informações estão organizadas como registros individuais e não temos uma visão sistematizada dos diferentes perfis de atendimentos presentes nessa população.

Sabemos que existem diferenças entre os atendimentos, mas não sabemos **quais perfis podem ser identificados**, **o que caracteriza cada grupo** e **como eles se distinguem nos padrões de utilização dos serviços hospitalares**.

Precisamos compreender melhor essa heterogeneidade e dispor de informações que possam apoiar discussões sobre a organização do cuidado e o planejamento assistencial.

A análise também deverá permitir investigar se os grupos apresentam diferenças na ocorrência histórica de reinternação. Essa informação, porém, não deverá determinar a formação dos grupos: queremos descobrir os perfis a partir das características dos atendimentos e, posteriormente, comparar os agrupamentos.

Os resultados deverão ser apresentados em linguagem compreensível para gestores e profissionais de saúde, por meio de uma aplicação que permita explorar os perfis identificados e consultar a qual grupo um atendimento concluído mais se aproxima.


### Por que este é um problema não supervisionado

Não existe uma variável-alvo que informe previamente a qual perfil cada atendimento pertence. A classificação que se busca produzir é justamente o resultado da análise. Isso muda alguns aspectos importantes do projeto:

1. **Não há acurácia de classificação para validar a segmentação**. A qualidade dos agrupamentos deverá ser examinada por meio de métricas próprias de aprendizado não supervisionado, análise da distribuição dos registros e interpretação das características de cada grupo.

2. **A reinternação precisa ser reservada**. A variável situacao_reinternacao está disponível na base, mas será utilizada somente depois da formação dos grupos, para caracterizar e comparar a ocorrência histórica de reinternação. Incorporá-la aos atributos de entrada alteraria a finalidade da análise.

3. **A interpretação dos grupos é parte central da avaliação**. Uma boa métrica de separação não é suficiente se os agrupamentos não apresentarem características compreensíveis ou relevantes para a questão de negócio.

4. **A atribuição de novos atendimentos é uma funcionalidade complementar**. A aplicação deverá reutilizar o pré-processador e o modelo ajustados durante o desenvolvimento, mas a capacidade de atribuir um novo registro não substitui a avaliação da qualidade da segmentação.

O projeto não pretende prever reinternações, diagnosticar condições clínicas ou recomendar tratamentos. Seu propósito é identificar e compreender perfis de atendimentos a partir dos dados históricos disponíveis.

## Marcos negociais
???+ abstract "Fase 1: Preparação do ambiente"
    - [x] Criar repositório gitlab
    - [x] Instalar ferramentas do projeto
    
???+ abstract "Fase 2: Entendimento de negócio"
    - [x] Elaborar projeto inicial
    - [x] Produzir relatório mineração dos dados

???+ abstract "Fase 3: Entendimento dos dados"    
    - [x] Gerar conjunto de dados
    - [x] Produzir relatório qualidade dos dados
    - [x] Realizar descrição dos dados
    - [x] Realizar análise exploratória
    - [x] Produzir relatório do entendimento dos dados

???+ abstract "Fase 4: Preparação dos dados"
    - [x] Gerar script de limpeza dos dados
    - [x] Gerar conjunto de dados processado
    - [x] Produzir relatório preparação dos dados

???+ abstract "Fase 5: Modelagem"
    - [x] Gerar desenho do experimento da modelagem
    - [x] Gerar script da modelagem
    - [x] Produzir relatório com os resultados

???+ abstract "Fase 6: Avaliação"
    - [x] Produzir relatório da avaliação dos resultados
    - [x] Produzir relatório das próximas etapas

???+ abstract "Fase 7: Implementação"
    - [x] Gerar desenho da implementação
    - [x] Desenvolver script da implementação
    - [x] Produzir relatório de monitoramento e manutenção dos modelos
    - [x] Produzir relatório final contendo todas as fases anteriores
  
**Situação**: a primeira iteração de modelagem e avaliação foi concluída. A avaliação recomendou novas iterações antes de considerar a solução validada para implantação operacional. O desenvolvimento da aplicação está em andamento, como parte do protótipo acadêmico.

## 1.1 · Determinar os objetivos de negócio

O que a organização quer realizar

Ampliar a compreensão sobre a heterogeneidade dos atendimentos hospitalares de pessoas com diabetes, identificando perfis com características demográficas, clínicas e assistenciais semelhantes.

A segmentação é o meio; o resultado esperado é produzir conhecimento sobre os diferentes perfis e seus padrões históricos de utilização dos serviços hospitalares, oferecendo subsídios para discussões sobre planejamento e organização do cuidado.

A solução deverá permitir que gestores e profissionais de saúde:

- reconheçam os diferentes perfis presentes nos registros;
- compreendam quais características distinguem os grupos;
- comparem padrões de utilização dos serviços hospitalares;
- investiguem diferenças na distribuição histórica de reinternação;
- consultem os agrupamentos por meio de uma aplicação interativa.

### Critérios de sucesso do negócio

| Critério | Métrica ou evidência esperada | Meta |
|:---|:---|:---|
| **Perfis de atendimentos identificados** | Existência de agrupamentos selecionados e caracterizados | Todos os grupos selecionados devem possuir descrição compreensível |
| **Características dos grupos compreendidas** | Comparação de atributos demográficos, clínicos e assistenciais | Apresentar as características que distinguem os agrupamentos |
| **Padrões de utilização hospitalar compreendidos** | Comparação de indicadores de utilização entre os grupos | Apresentar diferenças observadas nos indicadores analisados |
| **Reinternações históricas contextualizadas** | Distribuição de `situacao_reinternacao` por agrupamento | Apresentar e comparar a ocorrência histórica de reinternação |
| **Resultados disponibilizados aos usuários** | Aplicação interativa funcional | Permitir consultar e comparar os perfis identificados |
| **Resultados interpretáveis** | Coerência entre as características dos grupos e sua descrição | Produzir agrupamentos compreensíveis para a finalidade analítica |

Os critérios de negócio serão considerados em conjunto. A existência de grupos matematicamente separados não será suficiente se eles não puderem ser interpretados ou se não ampliarem a compreensão dos atendimentos.

## Avaliar a situação

A avaliação da situação de um projeto de ciência de dados é crucial para garantir o sucesso do projeto e maximizar o retorno sobre o investimento. Aqui estão algumas razões pelas quais é importante avaliar a situação de um projeto de ciência de dados:

### Recursos

#### Equipe técnica

| Nome               | Cargo / Função        | Responsabilidade
| :----------------- | :-------------------- | :--------------------
| José Alves Fereira Neto | Analista de Negócios  |  Conduzir a compreensão do problema (base, EDA, agenda), documentar o projeto e garantir o bom fluxo do desenvolvimento.
| João Pedro Rabelo Sobral | Engenheiro de Dados   | Apoiar o ajuste e a preparação dos dados e o desenvolvimento dos componentes de implementação.
| Filipe Lima Pioner  | Cientista de Dados    | Conduzir as atividades de modelagem e avaliação.

#### Especialistas de negócio

| Papel | Contribuição esperada |
|:---|:---|
| **Direção Hospitalar** | Reconhecer a relevância da análise e discutir seus possíveis subsídios ao planejamento hospitalar. |
| **Gestão Assistencial** | Contribuir para a interpretação dos padrões de utilização dos serviços e dos perfis identificados. |
| **Equipe Multiprofissional de Saúde** | Interpretar as características clínicas e assistenciais dos agrupamentos, considerando o contexto do cuidado. |
| **Gestão da Informação / Tecnologia** | Apoiar a disponibilização e a utilização da aplicação analítica.|

Os especialistas acima representam os papéis esperados no cenário hipotético. Não há participação formal de um hospital parceiro ou validação institucional dos resultados.

#### Equipe de infraestrutura

O desenvolvimento utiliza um ambiente computacional local, com Python e ferramentas de ciência de dados. A base original contém 101.766 registros e 50 variáveis, enquanto a base tratada contém 99.340 atendimentos e 26 colunas.

A preparação para modelagem produziu uma matriz com 99.340 registros e 51 features. Esse volume permite desenvolver as etapas iniciais em ambiente local, sem que o projeto dependa de infraestrutura distribuída ou de processamento em nuvem.

A infraestrutura disponível é utilizada para:

- leitura, limpeza e transformação dos dados;
- análise exploratória e visualização;
- execução de algoritmos de agrupamento;
- avaliação e caracterização dos resultados;
- persistência dos artefatos necessários à aplicação.

#### Recursos financeiros

O projeto possui finalidade acadêmica e utiliza uma base pública, ferramentas de desenvolvimento e bibliotecas de código aberto. Não foi estabelecido orçamento institucional nem estimativa financeira de retorno.

A análise de custo-benefício, portanto, não será apresentada como economia ou retorno financeiro comprovado. O valor esperado está relacionado à produção de conhecimento analítico, à demonstração de uma aplicação prática de aprendizado não supervisionado e à possibilidade de apoiar discussões sobre a organização dos serviços.

### Requisitos do projeto

#### Necessidades de negócio

- Agrupamentos interpretáveis: os grupos devem apresentar características que permitam compreender as diferenças entre os perfis de atendimentos.
- Caracterização multidimensional: a interpretação deve considerar conjuntamente aspectos demográficos, clínicos e assistenciais.
- Separação entre modelagem e caracterização: a situação de reinternação não deve participar da formação dos agrupamentos.
- Consulta dos resultados: a aplicação deve permitir explorar as características dos grupos e comparar seus indicadores.
- Atribuição de novos atendimentos: a solução deve possibilitar a aplicação do pré-processador e do modelo treinados a um atendimento concluído, desde que essa funcionalidade seja validada na etapa de implementação.
- Transparência das limitações: os resultados devem ser apresentados considerando a origem, o período e as limitações dos dados.

#### Requisitos funcionais

| # | Requisito |
|:---|:---|
| **RF1** | Identificar agrupamentos de atendimentos a partir de atributos demográficos, clínicos e assistenciais. |
| **RF2** | Atribuir cada registro analisado a um agrupamento, conforme a solução de modelagem selecionada. |
| **RF3** | Caracterizar os agrupamentos por meio de indicadores e distribuições das variáveis utilizadas. |
| **RF4** | Comparar os padrões de utilização dos serviços hospitalares entre os grupos. |
| **RF5** | Apresentar a distribuição histórica da situação de reinternação por agrupamento, sem utilizar essa variável na formação dos grupos. |
| **RF6** | Permitir que o usuário informe os atributos de um atendimento concluído e consulte o perfil atribuído pelo modelo, caso a solução selecionada permita essa operação. |
| **RF7** | Disponibilizar os resultados em uma aplicação interativa. |

#### Requisitos técnicos

| Ferramenta | Uso no projeto |
|:---|:---|
| **Git / GitHub** | Controle de versão e organização do código e dos documentos do projeto. |
| **uv** | Gerenciamento do ambiente Python e das dependências. |
| **Python** | Linguagem utilizada no processamento, análise e modelagem dos dados. |
| **Jupyter Notebook** | Desenvolvimento das etapas de compreensão, preparação, modelagem e avaliação. |
| **pandas e NumPy** | Manipulação, transformação e análise dos dados. |
| **scikit-learn** | Pré-processamento, codificação, escalonamento e algoritmos de aprendizado de máquina. |
| **Matplotlib e Seaborn** | Visualização e análise exploratória dos dados. |
| **SciPy** | Cálculos estatísticos e operações com distâncias. |
| **UMAP** | Redução não linear de dimensionalidade para investigação da estrutura dos dados. |
| **Joblib** | Persistência e recuperação do pré-processador e de outros artefatos de modelagem. |
| **Streamlit** | Desenvolvimento da aplicação interativa, atualmente em andamento. |
| **MkDocs Material** | Documentação técnica e apresentação do projeto. |

#### Requisitos de dados

| Requisito | Situação |
|:---|:---|
| **Base com informações demográficas, clínicas e assistenciais** | Atendido — a base original possui 50 variáveis com essas informações. |
| **Volume suficiente para investigação de agrupamentos** | Atendido — 101.766 atendimentos na origem e 99.340 após a preparação. |
| **Identificação da unidade de análise** | Atendido — cada registro representa um atendimento hospitalar. |
| **Identificadores preservados para verificações** | Atendido — identificadores mantidos na base tratada, mas excluídos dos atributos de entrada. |
| **Variável externa para caracterização dos grupos** | Atendido — `situacao_reinternacao` e `reinternacao_30d` permanecem reservadas à caracterização. |
| **Tratamento dos valores ausentes** | Atendido — marcadores de ausência padronizados e decisões documentadas. |
| **Representação adequada das variáveis** | Preparada — 22 atributos transformados em 51 features. A adequação dessa representação permanece uma questão de avaliação e de novas iterações. |
| **Compatibilidade com a aplicação** | Preparada inicialmente — pré-processador e descrição dos atributos persistidos e testados com um atendimento de exemplo. |

### Riscos e contingências

| Risco | Probabilidade | Impacto | Contingência ou tratamento |
|:---|:---|:---|:---|
| A base não representar a realidade atual dos hospitais | Alta | Alto | Declarar o período histórico e limitar as conclusões ao contexto dos dados analisados. |
| Os dados não representarem adequadamente outras populações | Alta | Alto | Considerar a origem norte-americana e evitar generalizações para o contexto brasileiro. |
| A ausência de exames influenciar a formação dos grupos | Alta | Alto | Examinar a representação de `Sem exame` e suas consequências na modelagem e interpretação. |
| As escalas e transformações influenciarem as distâncias | Média | Alto | Documentar o pré-processamento e avaliar os agrupamentos considerando a representação adotada. |
| A reinternação ser incorporada indevidamente à modelagem | Baixa | Eliminatório para a finalidade definida | Manter as variáveis de reinternação fora dos atributos de entrada e utilizá-las somente na caracterização posterior. |
| Atendimentos de um mesmo paciente aparecerem em diferentes grupos | Alta | Médio | Preservar o identificador do paciente para verificar a distribuição dos atendimentos entre os agrupamentos. |
| A atribuição de novos atendimentos gerar categorias ou valores não previstos | Média | Alto | Validar os valores de entrada e reutilizar o pré-processador persistido, com tratamento explícito de categorias desconhecidas. |
| O modelo não produzir grupos interpretáveis | Média | Alto | Comparar algoritmos e configurações, considerando métricas, distribuição e interpretação dos grupos. |
| O resultado ser interpretado como recomendação clínica | Média | Alto | Explicitar que a segmentação é exploratória e não substitui avaliação profissional ou protocolos assistenciais. |

### Análise custo-benefício

Como o projeto é acadêmico e não está vinculado a uma instituição hospitalar real, não há dados para estimar retorno financeiro, redução de custos ou impacto assistencial efetivo.

Como o projeto é acadêmico e não está vinculado a uma instituição hospitalar real, não há dados para estimar retorno financeiro, redução de custos ou impacto assistencial efetivo.

| Item | Consideração |
|:---|:---|
| **Custo — dados** | Utilização de uma base pública, sem aquisição de dados. |
| **Custo — infraestrutura** | Desenvolvimento em ambiente computacional local, com ferramentas de código aberto. |
| **Custo — esforço técnico** | Desenvolvimento individual das etapas de preparação, modelagem, avaliação, documentação e aplicação. |
| **Benefício — conhecimento** | Identificação de possíveis perfis de atendimentos e compreensão de suas características. |
| **Benefício — análise assistencial** | Comparação de padrões históricos de utilização dos serviços e reinternação. |
| **Benefício — disponibilização** | Organização dos resultados em uma aplicação interativa para consulta e exploração. |
| **Risco de não realizar a análise** | Permanecer com uma visão agregada dos registros, sem investigar possíveis diferenças entre os perfis de atendimentos. |

O benefício esperado é analítico e informacional. Qualquer afirmação sobre economia, melhoria de indicadores assistenciais ou impacto sobre a qualidade do cuidado exigiria validação em um contexto institucional real.

## Mineração de dados

A tarefa principal é o agrupamento (clustering), com o objetivo de identificar perfis de atendimentos hospitalares a partir de características demográficas, clínicas e assistenciais.

As metas técnicas deverão orientar a comparação dos algoritmos e a seleção da solução final, sem antecipar resultados.

| Meta técnica | Critério de avaliação |
|:---|:---|
| **Identificação de agrupamentos** | Comparar diferentes algoritmos e quantidades de grupos, considerando qualidade e interpretabilidade. |
| **Qualidade da separação** | Utilizar métricas apropriadas à tarefa, como *Silhouette Score*, considerando as características e limitações de cada representação. |
| **Coerência dos grupos** | Verificar se os agrupamentos apresentam características demográficas, clínicas e assistenciais compreensíveis. |
| **Distribuição dos registros** | Investigar grupos excessivamente pequenos ou concentrados, sem estabelecer proporções arbitrárias antes dos resultados. |
| **Caracterização externa** | Comparar os grupos quanto à utilização hospitalar e à situação histórica de reinternação, sem utilizar essa informação na formação dos agrupamentos. |
| **Atribuição de novos atendimentos** | Verificar a possibilidade de aplicar o pré-processador e o modelo treinados a novos registros. |
| **Reprodutibilidade** | Preservar os artefatos e as configurações necessários para reproduzir o processamento e a aplicação do modelo. |

!!! warning "O que não é meta de mineração"

**Prever a reinternação de pacientes.** Embora a base contenha a situação de reinternação, o projeto não utiliza essa informação como variável-alvo para treinamento de um classificador.

Também não pretende produzir diagnósticos, estimar risco clínico individual ou recomendar tratamentos. A proposta é identificar padrões e perfis nos atendimentos históricos.

## Produzir o plano do projeto

O projeto está organizado segundo as seis fases do CRISP-DM. A preparação do ambiente e a documentação são atividades de suporte ao desenvolvimento.

```mermaid
flowchart LR
    A["1 · Entendimento<br/>de negócio"] --> B["2 · Entendimento<br/>dos dados"]
    B --> C["3 · Preparação<br/>dos dados"]
    C --> D["4 · Modelagem"]
    D --> E["5 · Avaliação"]
    E --> F["6 · Implementação"]
    E -.->|"iterar"| B
    D -.->|"iterar"| C
```

| Fase | Entregável | Notebook / artefato | Situação |
|:---|:---|:---|:---|
| **1 · Entendimento do negócio** | Canvas, objetivos, critérios de sucesso e plano do projeto | Documentação do projeto | Concluída |
| **2 · Entendimento dos dados** | Dicionário, escalas e análise exploratória | Notebooks `00` e `01` | Concluída |
| **3 · Preparação dos dados** | Base tratada, matriz pré-processada e artefatos de transformação | Notebooks `02` e `03` | Concluída |
| **4 · Modelagem — primeira iteração** | Comparação de algoritmos, redução de dimensionalidade e regras de associação | Notebooks `04.0`, `04.1`, `04.2` e `04.3` | Concluída |
| **5 · Avaliação — primeira iteração** | Caracterização dos grupos, verificação dos critérios de sucesso e registro das limitações | Notebook `05` | Concluída |
| **Nova iteração** | Revisão da representação dos dados, experimentos complementares e nova avaliação | A planejar | Pendente |
| **6 · Implantação** | Aplicação interativa para consulta e atribuição de atendimentos | Aplicação Streamlit | Concluída |