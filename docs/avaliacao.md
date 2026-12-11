# Avaliação dos resultados

**CRISP-DM — Fase 5.** Enquanto a modelagem compara algoritmos e configurações, a avaliação investiga outra questão: **a solução selecionada atende aos objetivos do projeto?**

A resposta é construída a partir dos resultados do notebook `05-avaliacao`, confrontando os agrupamentos produzidos na fase anterior com os critérios de sucesso definidos para o projeto.

A avaliação está organizada em três etapas:

| Etapa | Entrega |
|:---|:---|
| **5.1 Avaliar os resultados** | Confronto entre os resultados da modelagem e os critérios de sucesso, análise da utilidade dos agrupamentos e decisão sobre a continuidade do projeto |
| **5.2 Revisar o processo** | Revisão das fases realizadas, identificação de limitações metodológicas e registro das principais descobertas |
| **5.3 Determinar as próximas etapas** | Definição da próxima ação a partir dos resultados e das limitações identificadas |

!!! warning "Decisão: iterar mais"
    A primeira iteração atendeu a **5 dos 8 critérios operacionais** avaliados. Entretanto, dois critérios importantes para a finalidade de negócio não foram alcançados: a diferenciação dos padrões de utilização dos serviços e a diferenciação da distribuição de reinternação entre os grupos.

    A Silhouette também ficou abaixo do parâmetro utilizado, indicando separação limitada entre os agrupamentos.

    A decisão é **iterar mais**, revisando a preparação dos dados e investigando outras representações e configurações de agrupamento. A aplicação poderá avançar como protótipo acadêmico, mas os resultados ainda não justificam considerar a segmentação validada para uso operacional ou clínico.

## 5.1 · Avaliar os resultados

### O modelo avaliado

O modelo principal avaliado foi o **BIRCH**, com parâmetro `threshold` igual a 0,5 e **três grupos**. A solução foi selecionada no notebook `04-0-modelagem-cluster`.

O modelo foi ajustado em uma amostra de 5.000 atendimentos, com um atendimento por paciente. Em seguida, o método `predict` foi utilizado para atribuir os grupos aos 99.340 atendimentos da base preparada.

A Silhouette da solução final foi estimada em aproximadamente **0,127**, utilizando uma amostra de 10.000 atendimentos da base completa.

A avaliação utiliza os grupos atribuídos e as características dos atendimentos, sem reajustar o modelo principal.

### Os critérios de sucesso

O notebook 05 operacionalizou oito critérios para examinar a solução. Os parâmetros quantitativos foram utilizados na avaliação, mas nem todos haviam sido pactuados previamente como metas de negócio. Por isso, os resultados devem ser interpretados como uma primeira operacionalização dos critérios, e não como metas originalmente estabelecidas antes da modelagem.

| Critério | Parâmetro utilizado | Obtido | Atende |
|:---|:---|:---|:-:|
| Quantidade de grupos | Entre 3 e 8 | 3 | ✅ |
| Tamanho mínimo do grupo | Pelo menos 5% dos atendimentos | 7,4% | ✅ |
| Diferenciação da utilização | Pelo menos 2 das 4 medidas com ε² ≥ 0,06 | Nenhuma das 4 medidas atingiu o limiar | ❌ |
| Diferenciação da reinternação | Razão entre maior e menor proporção de reinternação `<30` ≥ 1,25 | 1,11 | ❌ |
| Fidelidade do modelo auxiliar | RF surrogate ≥ 0,85 | 97,3% | ✅ |
| Estabilidade | ARI médio ≥ 0,60 | 0,688 | ✅ |
| Qualidade da separação | Silhouette ≥ 0,25 | 0,127 | ❌ |
| Capacidade de atribuição | Disponibilidade de `predict` | BIRCH disponibiliza `predict` | ✅ |

**Resultado: 5 de 8 critérios atendidos.**

#### Utilização dos serviços

A comparação entre os grupos considerou quatro medidas relacionadas à utilização hospitalar:

| Medida | Kruskal-Wallis (*p*) | Tamanho de efeito (ε²) |
|:---|---:|---:|
| Dias de internação | 1,3 × 10⁻¹⁵ | 0,001 |
| Quantidade de medicamentos | 7 × 10⁻¹⁷⁴ | 0,008 |
| Procedimentos laboratoriais | 0,0* | 0,056 |
| Internações anteriores | 2 × 10⁻⁷⁸ | 0,004 |

\* O valor 0,0 corresponde ao limite de representação numérica do resultado reportado, não a uma probabilidade literalmente igual a zero.

O teste de Kruskal-Wallis verifica se há diferenças nas distribuições entre os grupos. Entretanto, com uma base de quase 100 mil atendimentos, valores de *p* muito pequenos podem ocorrer mesmo quando as diferenças são pouco expressivas.

Por isso, a avaliação também considera o tamanho de efeito ε². Nenhuma das quatro medidas atingiu o valor de 0,06 utilizado como referência. Mesmo a quantidade de procedimentos laboratoriais, que apresentou o maior efeito, ficou abaixo desse limiar.

**Interpretação:** foram identificadas diferenças estatísticas, mas sua magnitude foi reduzida. A segmentação não demonstrou diferenciação suficiente dos padrões de utilização hospitalar segundo o critério adotado.

#### Distribuição de reinternação

A reinternação foi utilizada exclusivamente para caracterizar os grupos após o agrupamento. Ela não participou da formação dos segmentos.

| Indicador | Grupo A | Grupo B | Grupo C |
|:---|--:|--:|--:|
| Reinternação em menos de 30 dias | 11,9% | 10,7% | 10,9% |

A razão entre a maior e a menor proporção foi de **1,11**, abaixo do valor de referência de 1,25.

O teste qui-quadrado apresentou *p* = 1,5 × 10⁻¹²⁹, enquanto o V de Cramér foi de 0,055.

Assim como na análise de utilização, a significância estatística não deve ser confundida com relevância prática. O tamanho de efeito indica associação fraca entre o grupo e a situação de reinternação.

**Interpretação:** os três grupos apresentaram proporções relativamente próximas de reinternação em menos de 30 dias. Portanto, a primeira iteração não demonstrou perfis com diferenças expressivas nesse resultado.

#### Estabilidade e fidelidade

A avaliação também examinou a estabilidade da solução e a possibilidade de reproduzir os agrupamentos por meio de um modelo auxiliar.

- **Estabilidade — ARI médio de 0,688:** o índice de Rand ajustado indica consistência razoável dos agrupamentos nas variações examinadas.
- **Fidelidade — RF surrogate de 97,3%:** a Random Forest conseguiu reproduzir com elevada fidelidade os rótulos gerados pelo BIRCH.

Esses resultados apoiam a consistência computacional da solução, mas não demonstram que os grupos sejam clinicamente relevantes ou que representem segmentos assistenciais úteis.

A fidelidade do modelo auxiliar deve ser interpretada como capacidade de reproduzir os rótulos do algoritmo original, e não como acurácia clínica ou capacidade de prever reinternações.

### A segmentação representa perfis assistenciais distintos?

**Ainda não há evidência suficiente para afirmar isso.**

A caracterização dos três grupos revelou diferenças, principalmente em variáveis administrativas e relacionadas à admissão. Entretanto, algumas características foram semelhantes:

- a idade mediana aproximada foi de 65 anos nos três grupos;
- o diagnóstico circulatório foi o mais frequente em todos;
- as proporções de reinternação em menos de 30 dias ficaram entre 10,7% e 11,9%.

Além disso, as quatro medidas de utilização apresentaram tamanhos de efeito inferiores ao limiar adotado.

Isso indica que o BIRCH encontrou uma partição da base, mas a partição ainda não demonstrou uma diferenciação substantiva nos aspectos que motivaram o projeto.

A Silhouette de 0,127 reforça essa interpretação: os grupos apresentam separação geométrica limitada e não devem ser tratados como categorias naturalmente isoladas.

### Impacto operacional e financeiro

O projeto utiliza uma base pública e histórica, sem parceria com um hospital específico. O cenário de Gestão Assistencial apresentado no entendimento de negócio é hipotético e serve para orientar a aplicação dos resultados.

Por esse motivo, não há dados institucionais suficientes para estimar impacto financeiro, retorno sobre investimento, economia de recursos ou ganhos operacionais reais.

Também não seria adequado atribuir benefícios financeiros à segmentação antes de demonstrar que os grupos oferecem diferenciação útil para alguma decisão de gestão.

Do ponto de vista operacional, a primeira iteração demonstrou que:

- o BIRCH permite atribuir novos atendimentos por meio de `predict`;
- o pré-processador foi persistido para reutilização;
- os grupos podem ser caracterizados por tabelas e indicadores;
- os resultados podem ser disponibilizados em uma aplicação, cuja implementação está em desenvolvimento.

Entretanto, a possibilidade técnica de atribuição não equivale à validação de uma solução para uso hospitalar.

| Dimensão | Situação |
|:---|:---|
| Atribuição de atendimentos | Tecnicamente disponível pelo BIRCH |
| Reutilização do pré-processamento | Artefato persistido |
| Caracterização dos grupos | Realizada na primeira iteração |
| Diferenciação dos padrões de utilização | Insuficiente segundo o critério adotado |
| Diferenciação da reinternação | Insuficiente segundo o critério adotado |
| Aplicação de consulta | Em desenvolvimento |
| Validação com hospital parceiro | Não realizada |
| Impacto financeiro | Não estimado |

### Decisão formal

| Dimensão | Resultado |
|:---|:---|
| Critérios atendidos | **5 de 8** |
| Critérios críticos não atendidos | **Utilização dos serviços e reinternação** |
| Critério técnico não atendido | **Qualidade da separação (Silhouette)** |
| Estabilidade | **ARI médio de 0,688** |
| Fidelidade do modelo auxiliar | **97,3%** |
| Decisão | **Iterar mais** |

A decisão considera que a solução apresenta condições técnicas para reproduzir a atribuição dos grupos, mas não atende suficientemente à finalidade de negócio pretendida.

A continuidade do projeto deve priorizar a investigação de alternativas que produzam agrupamentos mais diferenciados, antes de considerar qualquer utilização operacional dos perfis.

## 5.2 · Revisar o processo

A revisão do processo considera as decisões tomadas nas fases anteriores, os resultados observados e as limitações identificadas durante a modelagem e avaliação.

### Análise das fases

| Fase | Notebooks / entregas | O que produziu | Situação |
|:---|:---|:---|:---|
| **1 · Entendimento do negócio** | Canvas e critérios de sucesso | Problema, objetivos, requisitos e critérios de avaliação | ✅ |
| **2 · Entendimento dos dados** | 00 · 01 | Conhecimento da base, dicionário, exploração e identificação de problemas | ✅ |
| **3 · Preparação dos dados** | 02 · 03 | Base tratada com 99.340 atendimentos e matriz de modelagem com 51 variáveis | ✅ |
| **4 · Modelagem** | 04.0 · 04.1 · 04.2 · 04.3 | Comparação de algoritmos, seleção do BIRCH, análise de PCA/UMAP e regras de associação | ⚠️ Primeira iteração concluída; limitações identificadas |
| **5 · Avaliação** | 05 | Avaliação dos critérios, análise de resultados e decisão de iterar | ✅ |
| **6 · Implantação** | Aplicação | Desenvolvimento da interface de consulta e integração dos artefatos | 🔄 Em desenvolvimento |

A fase 4 foi concluída em sua primeira iteração, mas os resultados da fase 5 indicaram a necessidade de retornar às etapas de preparação e modelagem.

### Limitações metodológicas identificadas

A avaliação e a revisão dos notebooks permitem registrar algumas questões que devem orientar a próxima iteração.

| # | Limitação ou questão | Onde aparece | Implicação | Encaminhamento |
|:-:|:---|:---|:---|:---|
| 1 | A matriz possui 51 variáveis transformadas, sendo 35 provenientes de *one-hot encoding* | 03 · 04.2 | A representação das variáveis pode influenciar as distâncias e a estrutura dos agrupamentos | Investigar outras formas de representação e ponderação dos atributos |
| 2 | A codificação ordinal pressupõe uma ordenação e, na representação utilizada, espaçamento entre níveis | 03 | A distância entre categorias pode não corresponder à diferença semântica real | Revisar a adequação da codificação ordinal |
| 3 | A categoria `Sem exame` foi tratada como nível da escala ordinal | 02 · 03 | Ausência de exame não representa necessariamente um nível inferior de resultado | Investigar uma representação que diferencie ausência de medição de resultado clínico |
| 4 | O BIRCH foi ajustado em uma amostra de 5.000 atendimentos e aplicado à base completa por `predict` | 04.0 | A solução depende da representatividade da amostra utilizada no ajuste | Investigar a sensibilidade da solução à composição da amostra |
| 5 | A análise complementar do notebook 04.1 utiliza protocolo diferente e não inclui o BIRCH | 04.1 | Os resultados não constituem uma comparação direta com a seleção principal | Manter a distinção entre os experimentos e, em nova iteração, estabelecer uma régua comum quando possível |
| 6 | O PCA foi aplicado à base completa, enquanto o UMAP foi aplicado a uma amostra de 5.000 atendimentos | 04.2 | As análises representam populações analíticas diferentes | Considerar essa diferença ao comparar os resultados |
| 7 | O modelo auxiliar da análise UMAP reproduz as coordenadas da redução | 04.2 | O R² elevado não valida os agrupamentos nem sua relevância clínica | Não interpretar o resultado como medida de qualidade assistencial |
| 8 | As regras de associação foram extraídas da base inteira, e não separadamente por grupo | 04.3 | As regras não caracterizam diretamente os grupos A, B e C | Se houver justificativa, investigar padrões de associação dentro de cada grupo |
| 9 | Atendimentos repetidos de um mesmo paciente podem influenciar a frequência das regras | 04.3 | Pacientes com mais registros têm maior peso na mineração de associações | Considerar análise de sensibilidade com um atendimento por paciente |
| 10 | A interpretação de variáveis disponíveis durante ou ao final da internação exige atenção temporal | 02 · 03 · 04.0 | A atribuição não pode ser interpretada como classificação disponível no início do atendimento | Restringir a aplicação a atendimentos concluídos, conforme o desenho atual |

Essas questões não invalidam automaticamente os resultados produzidos. Elas delimitam o alcance das conclusões e apontam aspectos que podem ser investigados para melhorar a próxima iteração.

### Descobertas principais

- A base preparada contém **99.340 atendimentos**, com **69.987 pacientes distintos**.
- O BIRCH produziu três grupos, com proporções de **55,7%, 36,9% e 7,4%**.
- A Silhouette de aproximadamente **0,127** indica separação limitada.
- As diferenças entre os grupos aparecem principalmente em variáveis administrativas e relacionadas à admissão.
- Nenhuma das quatro medidas de utilização atingiu o tamanho de efeito de 0,06.
- A razão entre a maior e a menor proporção de reinternação em menos de 30 dias foi de **1,11**.
- O ARI médio de **0,688** indica estabilidade razoável nas variações examinadas.
- A Random Forest auxiliar reproduziu os rótulos do BIRCH com fidelidade de **97,3%**.
- PCA, UMAP e regras de associação acrescentaram perspectivas complementares, mas não resolveram as limitações de diferenciação dos grupos.

### Hipóteses e interpretações que precisam ser revistas

| Interpretação inicial | O que a avaliação mostrou |
|:---|:---|
| A formação de grupos é suficiente para caracterizar perfis assistenciais | A partição existe, mas a diferenciação em utilização e reinternação foi limitada |
| Diferenças estatisticamente significativas representam diferenças relevantes | Os valores de *p* foram pequenos, mas os tamanhos de efeito foram reduzidos |
| Um modelo auxiliar com alta fidelidade valida os grupos | A fidelidade demonstra reprodução dos rótulos, não validade clínica |
| A estabilidade do algoritmo demonstra utilidade para o negócio | A estabilidade é uma propriedade técnica e não substitui a avaliação de utilidade |
| Regras de associação explicam os segmentos | As regras foram extraídas da base geral e não representam necessariamente cada grupo |

### Limitações gerais do projeto

- A base é histórica, referente a hospitais dos Estados Unidos entre 1999 e 2008. Seus padrões não podem ser generalizados diretamente para hospitais brasileiros atuais.
- A unidade de análise é o atendimento, não o paciente. Um mesmo paciente pode aparecer em diferentes grupos em atendimentos distintos.
- A variável `idade_aprox` representa o ponto médio de uma faixa etária, não a idade real.
- A variável `destino_alta` só é conhecida ao final do atendimento. Por isso, a aplicação deve receber exclusivamente atendimentos concluídos.
- A reinternação é utilizada para caracterização posterior, não para formar os agrupamentos.
- Não houve validação dos perfis com profissionais de um hospital parceiro.
- A aplicação ainda está em desenvolvimento e não representa implantação operacional concluída.

## 5.3 · Determinar as próximas etapas

A decisão da primeira avaliação é **iterar mais**, retornando às fases de preparação e modelagem.

A prioridade não é apenas aumentar a Silhouette. É investigar se outras representações dos atributos e outros algoritmos conseguem produzir grupos mais consistentes e com diferenças mais relevantes nos aspectos relacionados à utilização dos serviços.

### Próxima ação

| Situação observada | Próxima ação |
|:---|:---|
| Critérios técnicos e de negócio atendidos, com evidência de utilidade | Considerar a evolução para validação em contexto real |
| Parte dos critérios atendida, mas com limitações relevantes | **Iterar mais**, revisando preparação e modelagem |
| Maioria dos critérios não atendida ou ausência de evidência de utilidade | Reavaliar a pergunta de negócio e a adequação dos dados |

!!! abstract "Próxima ação: iterar mais"

    **Justificativa:** cinco dos oito critérios foram atendidos, mas os dois critérios relacionados à diferenciação dos padrões de utilização e reinternação falharam. A qualidade da separação também ficou abaixo do parâmetro utilizado.

    **Ações prioritárias:**

    - Revisar a representação das variáveis nominais e ordinais.
    - Investigar a influência das variáveis administrativas na formação dos grupos.
    - Avaliar alternativas de ponderação dos blocos de atributos.
    - Comparar novas configurações e algoritmos com critérios de avaliação consistentes.
    - Reavaliar a diferenciação dos grupos por meio de medidas de tamanho de efeito e distribuição de reinternação.
    - Examinar a estabilidade das novas soluções.

    **Em paralelo:** dar continuidade ao protótipo da aplicação, mantendo explícito que ele serve para demonstrar a atribuição e a consulta dos grupos, e não para recomendar decisões clínicas ou assistenciais.

A nova iteração deverá produzir uma avaliação comparável à primeira, registrando as alterações realizadas, os resultados obtidos e os critérios atendidos. Somente depois dessa revisão será possível decidir se a segmentação oferece evidências suficientes para avançar à validação em um contexto hospitalar real.