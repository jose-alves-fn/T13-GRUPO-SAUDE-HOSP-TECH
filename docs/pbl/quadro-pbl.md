
# Quadro PBL — os encontros

> Preenchido no início de cada encontro. É a evidência do raciocínio, não apenas do resultado.
>
> **Regra do quadro:** uma hipótese só sai da coluna 2 quando houver evidência que a confirme (vira Fato) ou que a refute (vira nota no relatório). Hipóteses refutadas não são apagadas — fazem parte do resultado e documentam a evolução do raciocínio da equipe.

---

## Encontro 1 — Confronto com o problema

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| A base reúne 101.766 registros de atendimentos hospitalares, correspondentes a 71.518 pacientes distintos. | Existem perfis distintos de pacientes com diabetes que podem ser identificados por meio de técnicas de agrupamento. | Como validar agrupamentos quando não existe uma classificação prévia dos pacientes? | Caracterizar a estrutura da base e elaborar o dicionário de dados. |
| Os dados são provenientes de 130 hospitais dos Estados Unidos e abrangem o período de 1999 a 2008. | As características demográficas, clínicas e assistenciais permitem identificar diferenças relevantes entre os perfis. | Como selecionar e preparar variáveis de diferentes tipos para algoritmos de agrupamento? | Realizar análise exploratória e identificar limitações de qualidade dos dados. |
| A base contém identificadores de pacientes e atendimentos, características demográficas, informações clínicas e registros de utilização dos serviços hospitalares. | Os agrupamentos poderão apresentar diferenças nos padrões históricos de utilização dos serviços. | Como escolher um algoritmo e determinar o número adequado de agrupamentos? | Definir os critérios técnicos para avaliação dos modelos de agrupamento. |
| A variável de situação de reinternação está disponível na base. | A ocorrência de reinternação pode apresentar diferenças entre os agrupamentos identificados. | Como analisar a reinternação sem utilizá-la como variável de entrada do modelo? | Definir a estratégia de análise da reinternação como variável externa à modelagem. |
| Um mesmo paciente pode possuir múltiplos registros de atendimento. | A escolha entre paciente e atendimento como unidade de análise pode alterar os perfis identificados. | Qual deve ser a unidade de análise: paciente ou atendimento hospitalar? | Avaliar as implicações metodológicas das duas possibilidades e definir critérios para a escolha. |

**Socialização.** A discussão central do projeto é compreender se os registros históricos permitem identificar perfis distintos de pacientes com diabetes. Uma questão metodológica importante surgiu dessa discussão: a base contém múltiplos atendimentos de um mesmo paciente, de modo que agrupar atendimentos não significa necessariamente agrupar pessoas. Além disso, a reinternação está disponível como informação na base, mas será utilizada externamente ao modelo, para investigar possíveis diferenças entre os agrupamentos identificados.

---

## Encontro 2 — Análise exploratória e preparação dos dados

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| A base possui 101.766 atendimentos e 71.518 pacientes distintos. | A consolidação dos atendimentos por paciente poderá produzir perfis mais representativos dos indivíduos. | Qual unidade de análise é mais adequada ao objetivo da segmentação: paciente ou atendimento? | Avaliar as implicações das duas possibilidades e definir a unidade de análise. |
| A variável `peso` apresenta 98.569 registros com ausência representada por `?` (96,86%). As variáveis de resultado de glicemia e hemoglobina glicada também apresentam elevados percentuais de valores ausentes. | Algumas variáveis com elevada ausência poderão ser excluídas, enquanto outras poderão ser mantidas mediante tratamento específico. | Como distinguir ausência estrutural, ausência de informação e valores não registrados? | Definir estratégias de tratamento dos valores ausentes e dos marcadores literais `?`. |
| As variáveis categóricas apresentam diferentes frequências, incluindo categorias raras e variáveis praticamente constantes. | A concentração de categorias pouco frequentes e variáveis sem variabilidade poderá prejudicar a formação e a interpretação dos agrupamentos. | Como tratar categorias raras e variáveis sem variabilidade na preparação dos dados? | Avaliar a necessidade de agrupar categorias e excluir variáveis constantes ou pouco informativas. |
| As variáveis numéricas discretas apresentam distribuições heterogêneas, com concentração de valores em zero em algumas medidas de utilização hospitalar e valores extremos em outras. | A aplicação direta de algoritmos baseados em distância poderá atribuir influência excessiva a determinadas variáveis. | Como tratar assimetria, valores extremos e diferenças de escala entre variáveis? | Avaliar transformações, tratamento de valores extremos e procedimentos de padronização. |
| A análise de associações identificou relações de diferentes intensidades entre variáveis categóricas e entre medidas de utilização hospitalar. | Algumas variáveis podem apresentar informações redundantes ou relações que influenciem a formação dos agrupamentos. | Como avaliar a redundância e a associação entre variáveis antes da modelagem? | Considerar os resultados da análise exploratória na seleção e preparação das variáveis. |
| A variável `situacao_reinternacao` está disponível na base e foi definida como informação externa à modelagem. | Os agrupamentos poderão apresentar distribuições distintas de reinternação. | Como preservar a variável de reinternação para caracterização posterior sem permitir sua influência na formação dos grupos? | Separar a variável de reinternação das variáveis destinadas ao agrupamento. |

**Socialização.** A análise exploratória evidenciou que a base apresenta limitações importantes relacionadas à ausência de informações, à concentração de registros em determinadas categorias e à heterogeneidade das variáveis. Também foram identificadas associações entre algumas características demográficas, clínicas e assistenciais. Essas evidências reforçam a necessidade de uma etapa criteriosa de preparação dos dados antes da modelagem. Permanecem em aberto decisões como a unidade de análise, o tratamento das variáveis com elevada ausência e a seleção das características que serão utilizadas no agrupamento.

---

## Encontro 3 — Preparação para a modelagem

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| ✅ Foram selecionados 22 atributos: 10 numéricos, 3 binários, 3 ordinais e 6 nominais. | A combinação das diferentes famílias de atributos pode representar dimensões complementares dos atendimentos. | Como a composição dos atributos influencia a distância entre os registros? | Comparar os resultados dos algoritmos e interpretar a contribuição das variáveis na formação dos grupos. |
| ✅ Seis variáveis numéricas receberam `log1p` antes do `MinMaxScaler`; as demais numéricas foram escalonadas. | A transformação pode reduzir a compressão provocada pela assimetria, preservando a ordenação dos valores. | A transformação adotada é adequada às distribuições e aos algoritmos escolhidos? | Avaliar os resultados da modelagem e a influência das transformações. |
| ✅ As variáveis binárias foram mantidas em 0/1, as ordinais foram codificadas e as nominais receberam *One-Hot Encoding*. | A representação pode permitir o uso de algoritmos baseados em distância, mas diferentes variáveis podem exercer influências distintas. | A codificação das variáveis ordinais e nominais representa adequadamente suas relações? | Investigar a influência das representações na formação e interpretação dos agrupamentos. |
| ✅ A matriz preparada contém 99.340 atendimentos e 51 *features*, sem valores ausentes e com valores entre 0 e 1. | A matriz está em condições de ser utilizada nas etapas de comparação de algoritmos. | Quais algoritmos e configurações são adequados a uma base com variáveis mistas e essa representação? | Aplicar e comparar alternativas de agrupamento no *notebook* de modelagem. |
| ✅ O pré-processador foi persistido e reproduziu a matriz após ser carregado novamente. Um atendimento individual também foi transformado com sucesso. | O mesmo *pipeline* poderá ser reutilizado na aplicação para transformar novos atendimentos. | Como garantir que a aplicação utilize exatamente as mesmas transformações empregadas na modelagem? | Reutilizar o pré-processador salvo e validar as entradas do formulário. |

**Próximos encontros — etapas ainda não realizadas**
> no nosso caso nossos encontros seguiram essa ordem 4 e 5

**Encontro 4 — Modelagem e comparação dos agrupamentos**

O encontro deverá registrar os algoritmos e configurações efetivamente testados, os resultados obtidos, as métricas de avaliação, a distribuição dos registros entre os grupos e as justificativas para a seleção de uma solução.

**Encontro 5 — Avaliação, interpretação e aplicação**

O encontro deverá registrar a caracterização dos grupos, a comparação da distribuição histórica de reinternação, as limitações identificadas e os resultados da implementação da aplicação interativa.

Nota: os encontros futuros permanecem como estrutura de planejamento. Não representam resultados já obtidos.


**<span style="color: red;">Como o professor escreveu no documento dele: </span>**

## Encontro 3 — Clusterização particional e hierárquica

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| ✅ A base tem 236 variáveis, mas posto 207: o *one-hot* cria 29 direções nulas | A maior silhueta indica o melhor modelo | O que a silhueta mede, exatamente? | Comparar todos os algoritmos na mesma régua: silhueta euclidiana |
| ✅ Nenhuma configuração aprovada passa de 0,102 de silhueta | O cotovelo e a silhueta apontam o mesmo *k* | Por que as distâncias se concentram em alta dimensão? | Traçar peso e silhueta de cada algoritmo, de *k* = 1 a 10 |
| ✅ O Mean Shift de maior silhueta (0,224) junta 99,9% num grupo | Haverá 3 ou 4 grupos naturais | Como comparar algoritmos que minimizam pesos diferentes? | Declarar uma regra de admissão antes de ler a silhueta |

**Hipótese derrubada.** «A maior silhueta indica o melhor modelo.» As maiores silhuetas
do 04-1 são de partições degeneradas: o DBSCAN marca 0,232 com 83,1% de ruído e o Mean
Shift, 0,224 com 99,9% dos imóveis num grupo só. Uma partição que separa meia dúzia de
exceções é trivialmente "bem separada". Daí a regra de admissão: nenhum grupo com mais
de 90% da carteira.

**Hipótese derrubada.** «O cotovelo e a silhueta apontam o mesmo *k*.» No k-means, o
cotovelo do peso está em *k* = 4 e a maior silhueta em *k* = 3.

**Hipótese confirmada, com ressalva.** «Haverá 3 ou 4 grupos naturais.» Os três
primeiros colocados do 04-0 e o vencedor do 04-1 escolhem **3 segmentos** — mas a
silhueta de 0,102 diz que eles são faixas de uma carteira contínua, e não grupos
isolados.

---



## Encontro 4 — Densidade, GMM e redução de dimensionalidade

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| ✅ O DBSCAN de maior silhueta deixa 83,1% como ruído | O DBSCAN vai encontrar grupos de forma arbitrária que o K-Means não vê | Como calibrar `eps` sem tentativa e erro? | Tirar os raios da curva k-distância |
| ✅ O UMAP é explicado em 95,7% por um modelo substituto | A variável mais relevante na redução é a mais relevante para o negócio | Como explicar uma redução não linear, que não tem cargas? | Explicar o UMAP com um modelo substituto |
| ✅ O PCA precisa de 59 componentes para 90% da variância | Reduzir a dimensão vai melhorar o agrupamento | Por que o MinMax favorece as binárias equilibradas? | Gravar as bases reduzidas para agrupar sobre elas |

**Hipótese derrubada.** «O DBSCAN vai encontrar grupos que o K-Means não vê.» Em ~200
dimensões a densidade se dilui e não há vale entre grupos. Nenhuma configuração de
DBSCAN ou Mean Shift passou na regra de admissão.

**Hipótese derrubada.** «A variável mais relevante na redução é a mais relevante para o
negócio.» O topo do PCA é quase todo nominal (`bairro`, revestimentos, `estilo`) porque,
com o MinMax, uma binária dividida meio a meio varia mais que uma contínua. O UMAP, que
preserva vizinhança, é dominado pela idade (66,9%).

**Hipótese em aberto.** «Reduzir a dimensão vai melhorar o agrupamento.» As bases
reduzidas estão gravadas, mas o agrupamento sobre elas ainda não foi feito.

---

## Encontro 5 — Regras, avaliação e implantação

| FATOS | HIPÓTESES | QUESTÕES DE APRENDIZAGEM | PLANO DE AÇÃO |
|:---|:---|:---|:---|
| ✅ Apriori, Eclat e FP-Growth devolvem os mesmos 31.601 conjuntos | Regras com lift alto são sempre descobertas | Por que lift, se já há confiança? | Separar as regras que terminam no preço |
| ✅ 23.403 regras fortes, com confiança ≥ 60% e lift ≥ 1,20 | O vencedor da silhueta passa nos critérios de negócio | Como avaliar um agrupamento pelo uso, e não pela geometria? | Declarar os critérios de sucesso no código, antes de ler o resultado |
| ✅ Um classificador acerta o segmento de 96,9% dos imóveis novos | A segmentação se paga no primeiro ano | Como estimar o impacto financeiro sem dado de venda futura? | Estimar três cenários com premissas declaradas |
| ✅ O menor segmento tem 23,8% da carteira | | | Decidir a próxima ação por regra declarada |

**Hipótese derrubada.** «Regras com lift alto são sempre descobertas.» As de maior lift
ligam itens derivados uns dos outros — `tem_segundo_pavimento` com
`estilo=Dois pavimentos`. São verdadeiras e não ensinam nada.

**Hipótese confirmada — na segunda execução.** «O vencedor da silhueta passa nos
critérios de negócio.» Na primeira execução, com o defeito das escalas, o vencedor
tinha 4 segmentos e o menor, com 6,4% da carteira, reprovava o critério crítico de
tamanho. Com as escalas corrigidas, o vencedor tem 3 segmentos, o menor com 23,8%, e
passa em todos os critérios críticos.

**Hipótese em aberto.** «A segmentação se paga no primeiro ano.» No cenário base, o
resultado é de US$ 513: passa na regra de aprovação, mas é um empate. Depende de
premissas que a área comercial ainda precisa validar.

---

## Consolidado das hipóteses

| # | Hipótese | Destino | Evidência |
|:-:|:---|:---|:---|
| H1 | O preço é o melhor separador e deveria ser usado | **descartada por método** | Critério eliminatório: descaracterizaria o problema |
| H2 | A ausência de 60% em `Mas Vnr Type` inviabiliza a coluna | **derrubada** | [Entendimento dos dados](../entendimento-dados.md#valores-sentinela) |
| H3 | Os discrepantes de área do terreno são erro | **derrubada** | [Análise exploratória](../analise-exploratoria.md) |
| H4 | A escala ordinal do 00 cobre todos os níveis da base | **derrubada** | [Entendimento dos dados](../entendimento-dados.md#as-escalas-ordinais) |
| H5 | A maior silhueta indica o melhor modelo | **derrubada** | [Modelagem](../modelagem.md#o-cotovelo-de-cada-algoritmo) |
| H6 | O cotovelo e a silhueta apontam o mesmo *k* | **derrubada** | [Modelagem](../modelagem.md#o-cotovelo-de-cada-algoritmo) |
| H7 | O DBSCAN encontrará grupos que o K-Means não vê | **derrubada** | [Modelagem](../modelagem.md#por-que-dbscan-e-mean-shift-falharam) |
| H8 | A variável mais relevante na redução é a mais relevante para o negócio | **derrubada** | [Modelagem](../modelagem.md#reducao-de-dimensionalidade) |
| H9 | Regras com lift alto são sempre descobertas | **derrubada** | [Modelagem](../modelagem.md#regras-de-associacao) |
| H10 | O vencedor da silhueta passa nos critérios de negócio | **confirmada** na segunda execução | [Avaliação](../avaliacao.md#os-criterios-de-sucesso) |
| H11 | Haverá 3 ou 4 grupos naturais | **confirmada, com ressalva** | 3 segmentos, mas silhueta de 0,102 |
| H12 | Reduzir a dimensão vai melhorar o agrupamento | **em aberto** | Bases reduzidas gravadas, agrupamento não feito |
| H13 | A segmentação se paga no primeiro ano | **em aberto** | US$ 513 no cenário base, com premissas a validar |

Oito hipóteses derrubadas, duas confirmadas, duas em aberto e uma descartada por
método. É o retrato honesto de como um projeto de dados anda: a maior parte do trabalho
é descobrir que o palpite inicial estava errado — e registrar por quê.
