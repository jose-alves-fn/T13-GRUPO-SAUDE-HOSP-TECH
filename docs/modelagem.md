# Modelagem

**CRISP-DM — Fase 4.** Investigar como os atendimentos hospitalares de pacientes com diabetes podem ser agrupados segundo características semelhantes, comparar diferentes algoritmos de *clustering* e analisar a estrutura dos dados por meio de técnicas complementares.

A modelagem está organizada em quatro notebooks, cada um voltado a uma pergunta específica:

| Notebook | Pergunta | Saída principal |
|:---|:---|:---|
| `04-0-modelagem-cluster` | Quais algoritmos e configurações produzem agrupamentos adequados aos critérios estabelecidos? | Modelo principal selecionado e grupo atribuído a cada atendimento |
| `04-1-modelagem-cotovelo` | Como o número de grupos influencia a qualidade das soluções dos diferentes algoritmos? | Comparação entre cotovelo, Silhouette e distribuição dos grupos |
| `04-2-modelagem-reducao` | Como a estrutura dos dados pode ser investigada por redução de dimensionalidade? | Representações por PCA e UMAP e análise da contribuição das variáveis |
| `04-3-modelagem-associacao` | Quais características aparecem frequentemente em conjunto nos atendimentos? | Conjuntos frequentes e regras de associação |

A fase corresponde principalmente aos objetivos **1**, **2** e **3** dos [critérios de sucesso](criterios-sucesso.md). O objetivo 4, relacionado à disponibilização dos resultados em uma aplicação, depende da implementação que está sendo desenvolvida com os artefatos produzidos nesta etapa.

## Unidade de análise

A unidade de análise é o **atendimento hospitalar**, representado por uma linha da base. Um mesmo paciente pode possuir vários atendimentos e, portanto, aparecer em mais de um grupo.

A entrada da modelagem é a matriz produzida no notebook 03, após a preparação e transformação dos dados:

- **99.340 atendimentos**;
- **22 atributos de entrada**;
- **51 variáveis transformadas** após o pré-processamento;
- **10 variáveis numéricas**, **3 binárias**, **3 ordinais** e **6 nominais** na representação anterior à transformação.

A matriz resultante combina variáveis numéricas escalonadas, variáveis binárias, atributos ordinais codificados e variáveis nominais transformadas por *one-hot encoding*.

Os identificadores dos atendimentos e pacientes não são utilizados como atributos de entrada dos algoritmos. A situação de reinternação e a variável derivada `reinternacao_30d` também permanecem fora da formação dos grupos, sendo reservadas à caracterização posterior.

Essa separação é importante porque o objetivo é investigar agrupamentos a partir das características dos atendimentos, e não construir grupos definidos previamente pelo próprio resultado de reinternação.

## O desenho dos experimentos

### Modelagem principal — notebook 04.0

O notebook 04.0 compara **11 algoritmos de agrupamento**, utilizando uma amostra de 5.000 atendimentos, com um atendimento por paciente e semente aleatória 42.

A comparação considera diferentes famílias de algoritmos e configurações. A seleção não se baseia exclusivamente na Silhouette: antes de comparar a qualidade das partições, são aplicados critérios para descartar soluções incompatíveis com a finalidade exploratória do projeto.

A regra de admissão considera:

1. **Entre 3 e 8 grupos** — quantidade considerada operacionalmente interpretável para o cenário proposto.
2. **Maior grupo com até 60% dos atendimentos** — evita soluções excessivamente concentradas em um único agrupamento.
3. **Menor grupo com pelo menos 5% dos atendimentos** — evita grupos residuais.
4. **Ruído de até 20%** — limita a proporção de atendimentos que eventualmente não recebam grupo em algoritmos que trabalham com ruído.
5. **Disponibilidade de `predict`** — permite atribuir novos atendimentos a partir do modelo ajustado.

Entre as configurações que passaram pelos filtros, a escolha considera a Silhouette e a distribuição dos grupos.

### Seleção do modelo

O algoritmo selecionado na modelagem principal foi o **BIRCH**, com três grupos e parâmetro `threshold` igual a 0,5.

O ajuste foi realizado na amostra de 5.000 atendimentos. Em seguida, o método `predict` foi utilizado para atribuir os grupos aos 99.340 atendimentos da base preparada.

A Silhouette final foi estimada em uma amostra de 10.000 atendimentos da base completa, resultando em aproximadamente **0,127**.

A escolha do BIRCH representa a melhor solução segundo o protocolo de comparação adotado no notebook 04.0. Isso não significa que os grupos estejam claramente separados ou que tenham demonstrado utilidade assistencial.

## Análise complementar do cotovelo — notebook 04.1

O notebook 04.1 investiga a relação entre o número de grupos e as métricas dos algoritmos, utilizando o método do cotovelo e a Silhouette.

Essa análise é complementar à seleção principal. Ela utiliza outro protocolo de comparação e não inclui o BIRCH entre os algoritmos examinados. Por isso, seus resultados não devem ser interpretados como uma substituição direta da escolha realizada no notebook 04.0.

Na comparação complementar, foram avaliados oito algoritmos. A seleção resultou no **K-Means com seis grupos**, com Silhouette de aproximadamente **0,115**.

Esse resultado não substitui o BIRCH como modelo principal do projeto. Ele mostra que, sob outro conjunto de experimentos e critérios, uma configuração diferente pode ser selecionada. A diferença reforça a importância de interpretar a escolha do algoritmo considerando o desenho experimental utilizado.

A Silhouette de aproximadamente 0,115 também indica separação limitada entre os grupos, não oferecendo evidência de uma estrutura naturalmente bem delimitada na base.

!!! note "Duas análises, protocolos diferentes"
    O notebook 04.0 selecionou o BIRCH com três grupos. O notebook 04.1 selecionou o K-Means com seis grupos em uma análise complementar.

    Os resultados devem permanecer identificados por notebook e protocolo. Não é adequado apresentar o K-Means como vencedor geral nem comparar diretamente os dois resultados sem considerar as diferenças entre os experimentos.

## Redução de dimensionalidade

O notebook 04.2 investiga a estrutura dos dados por meio de duas técnicas de redução de dimensionalidade: **Análise de Componentes Principais (PCA)** e **UMAP**.

Essas técnicas não são utilizadas para produzir os grupos principais do projeto. Seu propósito é complementar a investigação, permitindo examinar a estrutura das variáveis e identificar quais atributos contribuem para as representações reduzidas.

### PCA

O PCA foi aplicado à base completa de 99.340 atendimentos.

Foram necessários **21 componentes principais para representar pelo menos 90% da variância** dos dados.

A técnica transforma as variáveis originais em componentes que representam combinações lineares dos atributos. A análise das cargas permite investigar quais variáveis contribuem mais para a estrutura de variância representada.

Os resultados indicam participação importante de variáveis administrativas e assistenciais, com destaque para atributos relacionados à origem da admissão e ao sexo.

É importante observar que a contribuição para a variância não representa automaticamente importância clínica ou relevância para a gestão hospitalar.

### UMAP

O UMAP foi aplicado a uma amostra de 5.000 atendimentos, também com um atendimento por paciente, para investigar a organização local dos dados em um espaço de menor dimensionalidade.

A representação foi construída com cinco dimensões.

Como análise complementar, uma Random Forest foi utilizada como modelo auxiliar para aproximar as coordenadas produzidas pelo UMAP. O resultado foi um R² *out-of-bag* de aproximadamente **0,982**.

Esse valor indica que o modelo auxiliar conseguiu reproduzir as coordenadas da representação UMAP com elevada fidelidade. Não significa que os grupos sejam clinicamente válidos ou que a representação tenha capacidade preditiva sobre a reinternação.

A análise de importância das variáveis apontou influência expressiva de atributos administrativos e assistenciais, especialmente origem da admissão, sexo e tipo de admissão.

### Comparação das reduções

As análises de PCA e UMAP identificaram 11 variáveis em comum entre os respectivos conjuntos das 15 variáveis mais relevantes.

A convergência sugere que determinados atributos contribuem de forma consistente para a estrutura identificada pelas duas técnicas. Entretanto, as interpretações devem considerar que:

- o PCA foi aplicado à base completa;
- o UMAP foi aplicado a uma amostra de 5.000 atendimentos;
- as duas técnicas representam aspectos diferentes da estrutura dos dados;
- a importância de uma variável na redução não equivale à sua importância clínica ou à sua capacidade de distinguir grupos assistenciais.

!!! warning "Redução de dimensionalidade não é validação dos agrupamentos"
    O PCA e o UMAP ajudam a investigar a estrutura dos dados, mas não demonstram, isoladamente, que os grupos encontrados pelo BIRCH sejam adequados.

    Da mesma forma, o R² da Random Forest auxiliar mede a aproximação das coordenadas UMAP, e não a qualidade clínica dos agrupamentos.

## Regras de associação

O notebook 04.3 investiga padrões de coocorrência entre características dos atendimentos por meio de três algoritmos:

- **Apriori**;
- **Eclat**;
- **FP-Growth**.

Diferentemente do *clustering*, que procura agrupar atendimentos semelhantes, as regras de associação identificam conjuntos de características que aparecem frequentemente em conjunto nos registros.

As variáveis são convertidas em itens para permitir a mineração de conjuntos frequentes e a construção de regras. Os resultados são examinados por medidas como suporte, confiança e *lift*.

### Resultados

| Etapa | Resultado |
|:---|:---|
| Conjuntos frequentes encontrados | **2.478** |
| Concordância entre algoritmos | Os três métodos encontraram os mesmos conjuntos frequentes |
| Regras geradas | **12.526** |
| Regras gerais com confiança ≥ 60% e lift ≥ 1,20 | **509** |
| Regras relacionadas à reinternação `<30` com lift ≥ 1,20 | **52** |
| Regras relacionadas à internação longa | **206** |

Apriori, Eclat e FP-Growth encontraram os mesmos conjuntos frequentes nesta execução. A comparação também permitiu observar diferenças de desempenho computacional entre os métodos.

### Interpretação

As regras permitem identificar combinações recorrentes de características presentes nos atendimentos. Algumas podem revelar padrões úteis para investigação, enquanto outras apenas expressam relações esperadas entre variáveis que possuem associação estrutural ou semântica.

A taxa geral de reinternação em menos de 30 dias na base é de aproximadamente **11,4%**. Portanto, as regras relacionadas a esse resultado devem ser interpretadas considerando sua frequência de ocorrência e a diferença em relação à taxa de referência.

É importante destacar que:

- as regras foram extraídas da base como um todo, não de cada grupo A, B e C;
- uma regra de associação não representa uma relação causal;
- confiança e *lift* não significam capacidade de previsão individual;
- características observadas durante ou ao final do atendimento não devem ser interpretadas como informações disponíveis antes da internação.

!!! note "Análise complementar à segmentação"
    As regras de associação acrescentam uma perspectiva sobre a coocorrência de características na base, mas não validam os grupos produzidos pelo BIRCH nem demonstram que determinada regra seja característica exclusiva de um perfil.

## Os três grupos

A solução principal, produzida pelo BIRCH no notebook 04.0, resultou em três grupos de atendimentos.

| Indicador | Grupo A | Grupo B | Grupo C |
|:---|--:|--:|--:|
| Atendimentos | 55.340 | 36.650 | 7.350 |
| Proporção da base | 55,7% | 36,9% | 7,4% |
| Pacientes distintos | 40.453 | 30.638 | 5.789 |
| Reinternação em menos de 30 dias | 11,9% | 10,7% | 10,9% |

Os grupos apresentam diferenças de tamanho, mas todos atendem ao critério mínimo de participação utilizado na seleção da solução.

### Características observadas

A caracterização dos grupos identificou algumas semelhanças importantes:

- a idade mediana aproximada foi de 65 anos nos três grupos;
- o diagnóstico circulatório foi o mais frequente em todos;
- as diferenças mais evidentes apareceram em variáveis administrativas e relacionadas à admissão.

Esses resultados indicam que os agrupamentos não produziram, nesta primeira iteração, uma separação clínica claramente diferenciada.

A distribuição de reinternação também foi relativamente próxima entre os grupos. A proporção de reinternação em menos de 30 dias variou de 10,7% a 11,9%, sem uma diferença expressiva que sustentasse a interpretação de perfis com padrões de reinternação substancialmente distintos.

!!! warning "Os grupos são exploratórios"
    Os grupos A, B e C representam a partição produzida pelo algoritmo e permitem descrever a heterogeneidade encontrada na base.

    Entretanto, a Silhouette reduzida e os tamanhos de efeito limitados nas medidas de utilização indicam que a segmentação ainda não demonstrou diferenciação suficiente para ser considerada uma divisão consistente em perfis assistenciais.

## Limitações e resultados da primeira iteração

A primeira iteração produziu uma solução de agrupamento reproduzível, mas também revelou limitações importantes.

| Aspecto | Resultado | Implicação |
|:---|:---|:---|
| Separação dos grupos | Silhouette aproximada de 0,127 | Sobreposição e separação limitada entre os agrupamentos |
| Diferenciação da utilização | Nenhuma das quatro medidas examinadas atingiu ε² ≥ 0,06 | Diferenças estatísticas não demonstraram magnitude suficiente segundo o parâmetro adotado |
| Diferenciação da reinternação | Razão entre maior e menor proporção de reinternação `<30` de 1,11 | Diferença inferior ao valor de referência de 1,25 |
| Estabilidade | ARI médio de 0,688 | Consistência razoável nas variações examinadas |
| Modelo auxiliar | Fidelidade de 97,3% aos rótulos do BIRCH | Boa reprodução dos rótulos, sem validação clínica |
| Distribuição | Grupos com 55,7%, 36,9% e 7,4% dos atendimentos | Distribuição compatível com os filtros utilizados |

A avaliação consolidada está descrita no notebook 05 e na página de [critérios de sucesso](criterios-sucesso.md).

A decisão ao final da primeira iteração foi **iterar mais**. A solução não foi considerada suficientemente diferenciada nos aspectos de utilização e reinternação, embora tenha apresentado distribuição aceitável, estabilidade razoável e possibilidade técnica de atribuição de novos atendimentos.

As análises de PCA, UMAP e regras de associação acrescentaram informações sobre a estrutura dos dados, mas não resolveram as limitações identificadas na segmentação.

### Questões para a próxima iteração

Os resultados indicam que novas alternativas devem investigar:

- a influência das variáveis administrativas e assistenciais na formação dos grupos;
- a representação das variáveis nominais e ordinais no cálculo das distâncias;
- a influência da quantidade de variáveis derivadas de *one-hot encoding*;
- alternativas de preparação e ponderação dos atributos;
- algoritmos e configurações que possam produzir agrupamentos mais bem diferenciados;
- a estabilidade e a utilidade dos resultados diante de diferentes escolhas metodológicas.

Essas possibilidades devem ser tratadas como questões de investigação, não como soluções já comprovadas.

## Saídas da fase

Os principais artefatos produzidos ao longo da modelagem e da preparação para a aplicação incluem:

| Arquivo ou artefato | Conteúdo |
|:---|:---|
| `models/preprocessador.joblib` | Pré-processador ajustado no notebook 03, reutilizável na transformação de novos atendimentos |
| `models/atributos_modelo.json` | Descrição dos atributos utilizados no modelo |
| `models/selecionado.json` | Registro da configuração selecionada na modelagem principal |
| Modelo BIRCH persistido | Modelo principal ajustado para atribuição dos grupos |
| Base de segmentos | Identificadores dos atendimentos e respectivos grupos atribuídos |
| `data/processed/regras_associacao.csv` | Regras de associação produzidas no notebook 04.3 |

Os artefatos devem ser mantidos em correspondência com a versão do pré-processador e do modelo que os produziu. Essa correspondência é necessária para que a aplicação utilize as mesmas transformações e a mesma estrutura de atributos da modelagem.

## Reprodução

A reprodução da fase de modelagem depende da execução prévia das etapas de preparação dos dados e pré-processamento.

Os notebooks da fase 4 devem ser executados na sequência:

1. `04-0-modelagem-cluster`;
2. `04-1-modelagem-cotovelo`;
3. `04-2-modelagem-reducao`;
4. `04-3-modelagem-associacao`.

Cada notebook responde a uma questão complementar, e seus resultados devem ser interpretados considerando o respectivo desenho experimental.

A reprodução integral também depende da disponibilidade das dependências, dos arquivos de entrada e das configurações utilizadas em cada experimento.