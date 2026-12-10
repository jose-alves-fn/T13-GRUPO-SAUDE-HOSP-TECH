# Critérios de sucesso

O sucesso do projeto será avaliado pela capacidade de produzir agrupamentos de atendimentos hospitalares que sejam tecnicamente consistentes, interpretáveis e úteis para compreender a heterogeneidade da população atendida.

Cada objetivo está descrito no formato de história de usuário (Como / Quero / Para / Objetivo), acompanhado de critérios de aceite. Os critérios distinguem a utilidade esperada para o cenário de negócio da qualidade técnica dos resultados.

!!! info "Origem destes critérios"
    Os objetivos derivam do Canvas do Problema. Os critérios técnicos serão operacionalizados nos notebooks de modelagem e avaliação, antes da interpretação dos resultados, para evitar que a definição de sucesso seja ajustada apenas para favorecer um modelo. Como a modelagem ainda não foi realizada, os resultados e a situação de atendimento dos critérios serão preenchidos após a execução dos notebooks correspondentes.


## Visão geral

| # | Objetivo de negócio | Solicitante | Entrega principal | Situação |
|:---|:---|:---|:---|:---|
| **1** | Identificar perfis de atendimentos hospitalares | Direção Hospitalar | Agrupamentos de atendimentos e comparação entre soluções de *clustering* | ⏳ Pendente |
| **2** | Caracterizar os perfis identificados | Gestão Assistencial | Descrição das características de cada grupo | ⏳ Pendente |
| **3** | Compreender diferenças nos padrões de utilização e reinternação | Equipe Multiprofissional | Comparação de utilização dos serviços e distribuição de reinternação entre grupos | ⏳ Pendente |
| **4** | Disponibilizar os resultados em formato consultável | Gestão da Informação / TI | Aplicação para consulta e atribuição de novos atendimentos | ⏳ Pendente |

---

## 1. Identificar perfis de atendimentos hospitalares

???+ success "Objetivo 1 — critérios a avaliar"
    **Como** Direção Hospitalar  
    **Quero** identificar grupos de atendimentos com características semelhantes  
    **Para** compreender melhor a heterogeneidade dos atendimentos realizados  
    **Objetivo** produzir uma segmentação que permita analisar a população atendida para além dos indicadores agregados.

    **Critérios de aceite:**

    - [ ] **Agrupamentos identificáveis** — o processo de modelagem deve produzir soluções de clustering que permitam distinguir grupos de atendimentos segundo os atributos selecionados.
    - [ ] **Qualidade da separação** — as soluções devem ser comparadas por métricas de avaliação de agrupamento, incluindo a Silhouette, considerando suas limitações e a estrutura dos dados.
    - [ ] **Distribuição dos atendimentos** — os grupos devem ser examinados quanto à quantidade e à proporção de atendimentos, identificando soluções excessivamente concentradas ou com grupos muito pequenos.
    - [ ] **Coerência dos resultados** — os agrupamentos devem apresentar características que possam ser interpretadas à luz dos atributos clínicos, demográficos e de utilização dos serviços.

    **Entrega:** comparação de algoritmos e configurações, identificação da solução selecionada e base com os identificadores dos atendimentos e seus respectivos grupos.

    **Entrega:** [varredura e escolha do modelo](modelagem.md#os-algoritmos-comparados) ·
    `data/processed/segmentos.csv` · `models/selecionado.json`

## 2. Caracterizar os perfis identificados

???+ info "Objetivo 2 — critérios a avaliar"
    "Objetivo 2 — critérios a avaliar"
    **Como** Gestão Assistencial  
    **Quero** conhecer as características que distinguem cada grupo de atendimentos  
    **Para** compreender quais combinações de características estão associadas aos diferentes perfis  
    **Objetivo** transformar os agrupamentos estatísticos em descrições compreensíveis para a discussão sobre a população atendida.

    **Critérios de aceite:**

    - [ ] **Caracterização dos grupos** — cada agrupamento deve ser descrito por suas principais características demográficas, clínicas e de utilização dos serviços.
    - [ ] **Identificação de diferenças** — devem ser identificados os atributos que mais distinguem os grupos, evitando descrições baseadas apenas em médias ou em uma única variável.
    - [ ] **Interpretabilidade** — as descrições devem permitir compreender as diferenças entre os grupos sem depender da leitura direta dos códigos ou da estrutura interna do algoritmo.
    - [ ] **Consistência da interpretação** — os nomes e as descrições atribuídos aos grupos devem corresponder aos padrões efetivamente observados nos dados, sem sugerir diagnósticos ou condições que a base não permita afirmar.

    **Entrega:** perfil descritivo dos agrupamentos, com tabelas e visualizações que apoiem a interpretação dos resultados.

    **Entrega:** [os três segmentos](modelagem.md#os-tres-segmentos)

## 3. Encontrar padrões de coocorrência que sustentem a segmentação

???+ info "Objetivo 3 — critérios a avaliar"
    **Como** Equipe Multiprofissional  
    **Quero** comparar os padrões de utilização dos serviços e a distribuição de reinternação entre os grupos  
    **Para** compreender como esses aspectos se apresentam nos diferentes perfis de atendimentos  
    **Objetivo** acrescentar uma perspectiva de análise sobre a utilização hospitalar e a reinternação histórica.

    **Critérios de aceite:**

    - [ ] **Padrões de utilização** — os grupos devem ser comparados quanto a variáveis como tempo de internação, quantidade de medicamentos, procedimentos e atendimentos anteriores.
    - [ ] **Distribuição de reinternação** — devem ser apresentadas as proporções de atendimentos com situação de reinternação `NO`, `<30` e `>30` em cada grupo.
    - [ ] **Comparação entre grupos** — diferenças observadas devem ser descritas com apoio de estatísticas e visualizações apropriadas, considerando a distribuição e as limitações dos dados.
    - [ ] **Separação entre agrupamento e caracterização** — as variáveis de reinternação devem permanecer externas à formação dos grupos, sendo utilizadas somente na caracterização posterior.

    **Entrega:** análise comparativa dos padrões de utilização e das distribuições de reinternação entre os agrupamentos.

    **Entrega:** [Regras de associação](modelagem.md#regras-de-associacao) ·
    `data/processed/regras_associacao.csv`

## 4. Disponibilizar os resultados em formato consultável

???+ info "Objetivo 4 — critérios a avaliar"
    **Como** Gestão da Informação / TI  
    **Quero** consultar o grupo ao qual um atendimento concluído mais se assemelha  
    **Para** acessar os resultados da segmentação sem precisar executar os notebooks de análise  
    **Objetivo** tornar os resultados do projeto acessíveis por meio de uma aplicação de consulta.

    **Critérios de aceite:**

    - [ ] **Atribuição de novo atendimento** — a aplicação deve receber os atributos de um atendimento concluído e atribuí-lo a um dos grupos identificados pelo modelo.
    - [ ] **Reprodução do pré-processamento** — a aplicação deve utilizar o mesmo pré-processador ajustado na etapa de preparação dos dados, preservando as transformações e codificações utilizadas na modelagem.
    - [ ] **Apresentação do resultado** — a consulta deve apresentar o grupo atribuído e suas características, incluindo a distribuição histórica de reinternação correspondente.
    - [ ] **Validação das entradas** — os valores informados devem respeitar as categorias e os limites definidos para os atributos utilizados pelo modelo.
    - [ ] **Reprodutibilidade** — os artefatos necessários à aplicação, como pré-processador, modelo e descrição dos atributos, devem ser persistidos e permitir a reprodução da atribuição.

**Entrega:** aplicação interativa para consulta de atendimentos, apoiada pelos artefatos persistidos do pré-processamento e da modelagem.

---

## Critérios de sucesso técnico

Além dos objetivos de negócio, a solução de clustering deverá ser avaliada segundo critérios técnicos que permitam justificar a escolha do modelo.

| Dimensão | Critério de avaliação | Finalidade |
|:---|:---|:---|
| **Qualidade dos agrupamentos** | Métricas de validação interna, incluindo *Silhouette* | Examinar a coesão e a separação dos grupos |
| **Distribuição** | Quantidade e proporção de atendimentos por grupo | Identificar soluções concentradas ou com grupos muito pequenos |
| **Interpretabilidade** | Diferenças descritivas entre os grupos | Verificar se os agrupamentos podem ser compreendidos |
| **Estabilidade** | Comportamento dos agrupamentos diante de variações pertinentes no processo | Examinar a consistência da solução |
| **Reprodutibilidade** | Persistência e reutilização do pré-processador e do modelo | Garantir que novos atendimentos sejam tratados no mesmo espaço de atributos |
| **Aplicabilidade** | Atribuição de atendimentos concluídos e apresentação dos resultados | Verificar se a solução pode ser utilizada fora dos *notebooks* |

Os critérios não estabelecem antecipadamente um número obrigatório de grupos ou um valor mínimo arbitrário de Silhouette. A escolha deverá considerar conjuntamente a qualidade das métricas, a distribuição dos atendimentos, a interpretabilidade e a finalidade exploratória do projeto.

## Critérios de negócio e limites de interpretação

Os resultados deste projeto devem ser compreendidos como subsídios para análise e discussão sobre os perfis de atendimentos, não como recomendações clínicas ou decisões automatizadas de cuidado.

A base utilizada é histórica, referente a hospitais dos Estados Unidos entre 1999 e 2008. Portanto, os agrupamentos não podem ser tratados como representação atual da população hospitalar brasileira nem como referência direta para protocolos assistenciais.

A reinternação será utilizada exclusivamente para caracterizar os grupos depois da modelagem. Sua distribuição poderá revelar diferenças entre os agrupamentos, mas não permitirá afirmar que pertencer a determinado grupo causa ou prevê uma reinternação.

Por fim, a aplicação será destinada à consulta de atendimentos concluídos, uma vez que o conjunto de atributos inclui informações disponíveis somente após o encerramento da internação, como o destino da alta.