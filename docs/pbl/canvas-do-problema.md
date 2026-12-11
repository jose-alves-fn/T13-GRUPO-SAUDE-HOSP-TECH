# Canvas do Problema

> Documento de definição e rastreabilidade do projeto. Registra o contexto, a necessidade que motiva a análise, os objetivos, os critérios de sucesso e as decisões esperadas a partir dos resultados.

**Equipe:** Projeto acadêmico · **Trilha:** Ciência de Dados aplicada à Saúde ·
**Versão:** 1.2 · **Data:** 11/12/2026

---

## 1 · Contexto de negócio

O projeto considera um cenário institucional hipotético de um hospital que atende pessoas com diabetes e dispõe de registros históricos de atendimentos hospitalares. A proposta utiliza a base pública Diabetes 130-US Hospitals for Years 1999–2008, que reúne informações demográficas, clínicas e assistenciais de 130 hospitais dos Estados Unidos.

A iniciativa busca utilizar técnicas de aprendizado não supervisionado para identificar perfis de atendimentos com características semelhantes, permitindo compreender melhor a heterogeneidade dos registros e os diferentes padrões de utilização dos serviços hospitalares.

Quem decide o quê:

- **Direção Hospitalar:** reconhece a relevância institucional da análise e seus possíveis subsídios ao planejamento hospitalar.
- **Gestão Assistencial:** identifica necessidades de compreensão dos perfis de atendimentos e dos padrões de utilização dos serviços hospitalares.
- **Equipe Multiprofissional de Saúde:** consulta e interpreta as características dos agrupamentos como informação complementar para discussões sobre organização do cuidado.
- **Gestão da Informação / Tecnologia**: apoia a disponibilização, manutenção e utilização da aplicação analítica.

## 2 · A dor

Os atendimentos de pessoas com diabetes apresentam características demográficas, clínicas e assistenciais heterogêneas. Entretanto, uma análise agregada dos registros pode não evidenciar diferenças entre os perfis de atendimentos e seus padrões de utilização dos serviços hospitalares.

A necessidade identificada é desenvolver uma abordagem analítica que permita reconhecer essas diferenças, organizar os registros em agrupamentos interpretáveis e investigar como os grupos se distinguem quanto à utilização hospitalar e à ocorrência histórica de reinternação.

Quem sofre com isso:

- **Direção Hospitalar**, que precisa discutir planejamento e organização dos serviços sem uma visão suficientemente detalhada das características da população atendida e de seus padrões históricos de utilização hospitalar.
- **Gestão Assistencial**, que precisa compreender a heterogeneidade dos atendimentos e dispor de uma visão sistematizada dos diferentes perfis registrados.
- **Equipe Multiprofissional de Saúde**, que precisa compreender diferenças entre os perfis clínicos e assistenciais, mas nem sempre dispõe de informações organizadas para evidenciar essas particularidades.
  
## 3 · Objetivo de negócio

Compreender melhor a heterogeneidade dos atendimentos hospitalares de pessoas com diabetes, identificando perfis com características demográficas, clínicas e assistenciais semelhantes e gerando subsídios para a análise dos padrões de utilização dos serviços hospitalares e para discussões sobre a organização do cuidado.

> Não é "fazer um K-Means". É produzir conhecimento sobre os atendimentos e oferecer informações que possam apoiar a compreensão da população atendida e o planejamento assistencial.

## 4 · Critério de sucesso do negócio

| Critério | Meta |
|:---|:---|
| **Perfis de atendimentos identificados e caracterizados** | Os agrupamentos selecionados devem possuir descrição compreensível de suas características demográficas, clínicas e assistenciais. |
| **Padrões de utilização hospitalar compreendidos** | Apresentar e comparar indicadores de utilização dos serviços entre os perfis identificados, verificando se as diferenças possuem relevância prática. |
| **Reinternações históricas contextualizadas** | Apresentar a distribuição da situação de reinternação entre os perfis, permitindo investigar possíveis diferenças entre os grupos. |
| **Informações disponibilizadas à gestão e à equipe assistencial** | Disponibilizar, como produto pretendido, uma aplicação interativa para consultar e comparar os perfis identificados. |
| **Resultados interpretáveis** | Apresentar agrupamentos com características suficientemente distintas e compreensíveis para subsidiar discussões sobre a população atendida e a organização do cuidado. |

**Situação após a primeira avaliação:** os três agrupamentos foram caracterizados, mas a solução ainda não atende plenamente à finalidade proposta. As diferenças nas medidas de utilização apresentaram tamanhos de efeito pequenos, e a distribuição histórica de reinternação não atingiu o critério de diferenciação prática definido. A separação geométrica também foi fraca. Portanto, a solução permanece em desenvolvimento, com decisão de realizar nova iteração.

## 5 · Meta de mineração

**Agrupamento (segmentação)** como tarefa principal de mineração de dados, utilizando técnicas de aprendizado não supervisionado para identificar perfis de atendimentos hospitalares com características demográficas, clínicas e assistenciais semelhantes.

A análise buscará caracterizar os agrupamentos identificados e investigar diferenças entre eles nos padrões históricos de utilização dos serviços hospitalares.

A variável **situação de reinternação** será utilizada como informação externa para caracterizar e comparar os agrupamentos, não como variável de entrada do modelo.

**Não é um projeto de previsão ou classificação supervisionada**. O objetivo não é prever a reinternação de um atendimento, mas identificar e compreender perfis distintos nos registros analisados.

As regras de associação constituem uma análise complementar, realizada sobre a base geral de atendimentos. Seus resultados não devem ser confundidos com características específicas dos perfis formados pelo algoritmo de agrupamento.

## 6 · Critério de sucesso técnico

Os critérios técnicos foram organizados em duas etapas: os critérios gerais que orientaram a comparação dos modelos e os limites operacionais utilizados na avaliação da primeira solução.

| Critério | Como será avaliado | Prioridade |
|:---|:---|:---|
| **Número de agrupamentos** | Comparação de diferentes quantidades de grupos, considerando qualidade e interpretabilidade. | Crítico |
| **Qualidade da separação** | Métricas de avaliação de agrupamentos, como *Silhouette Score*, interpretadas de acordo com a estrutura dos dados e o algoritmo. | Crítico |
| **Coerência dos agrupamentos** | Análise das características demográficas, clínicas e assistenciais de cada grupo. | Crítico |
| **Distribuição dos registros** | Verificação de grupos excessivamente pequenos ou concentrados, considerando sua possibilidade de interpretação. | Crítico |
| **Estabilidade dos agrupamentos** | Investigação da consistência dos resultados diante de variações nos dados ou na configuração da modelagem. | Não crítico |
| **Atribuição de novos atendimentos** | Verificação da capacidade de aplicar o modelo treinado e o pré-processador a um novo registro. | Não crítico |

Na avaliação da primeira solução, foram operacionalizados os seguintes limites:

- Entre 3 e 8 agrupamentos;
- Participação mínima de 5% para o menor grupo;
- Tamanho máximo de 60% para o maior grupo na seleção inicial;
- Tamanho de efeito mínimo de (\varepsilon^2 = 0,06) para as medidas de utilização;
- Razão mínima de 1,25 entre a maior e a menor taxa de reinternação em até 30 dias;
- Fidelidade mínima de 85% para o modelo substituto;
- ARI mínimo de 0,60 para a estabilidade;
- Silhueta de referência de 0,25, utilizada como critério não crítico na avaliação.

Esses limites foram operacionalizados nos experimentos e na avaliação. Não devem ser apresentados como se todos tivessem sido definidos previamente na formulação inicial do problema de negócio.

A avaliação deve considerar o conjunto de evidências, e não apenas o resultado de uma métrica isolada. A atribuição de novos atendimentos é uma funcionalidade desejável da aplicação, mas não deve ser confundida com a qualidade da segmentação.

**Resultado da primeira avaliação:** cinco dos oito critérios foram atendidos. Falharam dois critérios críticos — diferenciação dos padrões de utilização e diferenciação da reinternação — e um critério não crítico, relativo à silhueta. A decisão foi iterar mais, e não implantar a solução atual.

## 7 · Entidade de análise

**Unidade de análise definida: atendimento hospitalar.**

Cada linha da base representa um atendimento. Um mesmo paciente pode aparecer em diferentes registros e, consequentemente, pode estar associado a agrupamentos distintos em atendimentos diferentes.

A base original contém 101.766 registros de atendimentos hospitalares, correspondentes a 71.518 pacientes distintos.

A escolha foi mantida durante a preparação dos dados porque preserva as características de cada episódio hospitalar, sem exigir a consolidação de múltiplos atendimentos em um único perfil individual.

O identificador do paciente foi preservado na base tratada para permitir verificações posteriores sobre a distribuição dos atendimentos de uma mesma pessoa entre os agrupamentos. Entretanto, os identificadores não são utilizados como atributos de entrada do modelo.

Na avaliação, verificou-se que 46% dos atendimentos pertencem a pacientes com mais de um registro na base. Entre os pacientes recorrentes, 58,4% tiveram todos os atendimentos associados a um único perfil, enquanto 41,6% apareceram em mais de um. Essa constatação é compatível com a unidade de análise adotada, mas reforça a necessidade de investigar a sensibilidade dos resultados à repetição de pacientes.

## 8 · Fonte e volume dos dados

| Item | Valor |
|:---|:---|
| **Origem** | UCI Machine Learning Repository — *Diabetes 130-US Hospitals for Years 1999–2008* |
| **Autoria / referência** | Strack et al. (2014), estudo publicado no *BioMed Research International* |
| **Acesso** | Repositório público UCI Machine Learning Repository |
| **Volume original** | 101.766 registros de atendimentos × 50 variáveis |
| **Pacientes distintos** | 71.518 |
| **Instituições** | 130 hospitais dos Estados Unidos |
| **Período** | 1999 a 2008 |
| **Formato principal** | CSV (`diabetic_data.csv`) |
| **Dados pessoais** | Contém identificadores codificados de pacientes e atendimentos (`patient_nbr` e `encounter_id`), sem identificação nominal direta. |

**Fonte:** [UCI Machine Learning Repository — Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes+130+us+hospitals+for+years+1999+2008).

Após a preparação, a base tratada contém 99.340 atendimentos e 26 colunas, incluindo atributos, identificadores e variáveis reservadas à caracterização.

A matriz pré-processada contém os mesmos 99.340 atendimentos representados por 51 features, derivadas dos 22 atributos selecionados.

## 9 · Perguntas orientadas a dados (SMART)

1. **Quais perfis de atendimentos podem ser identificados a partir das características demográficas, clínicas e assistenciais, utilizando técnicas de agrupamento?** 
   → Resposta obtida: o notebook 04.0 selecionou o BIRCH com três agrupamentos. Os grupos A, B e C representam, respectivamente, 55,7%, 36,9% e 7,4% dos atendimentos. Uma comparação complementar no notebook 04.1 selecionou K-Means com seis grupos, mas não incluiu o BIRCH. Portanto, os resultados representam experimentos distintos, e a seleção ainda precisa ser consolidada na próxima iteração. Referência: notebooks de modelagem 04.0 e 04.1.
   [A escolha do modelo](../modelagem.md#a-escolha-do-modelo)

2. **Quais características distinguem os agrupamentos identificados?** 
   → Resposta obtida: os perfis apresentam diferenças nas características de admissão e origem do atendimento, entre outras. O Perfil A concentra atendimentos de emergência e provenientes de pronto-socorro; o Perfil B apresenta maior participação de encaminhamentos médicos e admissões eletivas; o Perfil C concentra registros com origem não informada. As medianas de idade aproximada e o diagnóstico principal mais frequente são semelhantes entre os grupos, o que limita a interpretação de diferenças clínicas mais amplas. Referência: notebooks 04.0 e 05.
   [Leitura de negócio](../avaliacao.md#quanto-vale-cada-segmento)

3. **Como os padrões de utilização dos serviços hospitalares variam entre os agrupamentos?** 
   → Resposta obtida: foram identificadas diferenças estatisticamente significativas nas quatro medidas avaliadas, mas os tamanhos de efeito foram pequenos. Nenhuma das medidas atingiu o limite de 0,06. Portanto, a primeira solução não demonstrou diferenciação prática suficiente dos padrões de utilização hospitalar.Referência: notebook 05 — avaliação dos critérios. [Regras de associação](../modelagem.md#regras-de-associacao)

4. **A ocorrência histórica de reinternação apresenta diferenças entre os agrupamentos?** 
   → Resposta obtida: a reinternação em até 30 dias variou de 10,7% a 11,9% entre os perfis. A razão entre a maior e a menor taxa foi 1,11, abaixo do limite de 1,25 definido na avaliação. Embora a associação tenha sido estatisticamente significativa, o tamanho de efeito foi pequeno. A evidência não sustenta uma diferenciação prática relevante entre os perfis. Referência: notebook 05 — avaliação dos critérios. [DBSCAN](../modelagem.md#por-que-dbscan-e-mean-shift-falharam)

5. **Os agrupamentos apresentam qualidade e interpretabilidade suficientes para subsidiar a compreensão dos perfis identificados?**
   → Resposta obtida: a primeira solução apresentou três grupos caracterizáveis, cobertura de 100%, ARI médio de 0,688 nas dez amostras de estabilidade e fidelidade média de 97,3% de um modelo substituto aos rótulos do BIRCH. Entretanto, a silhueta foi 0,127 e os critérios críticos de diferenciação da utilização e da reinternação não foram atendidos. A solução ainda não apresenta evidências suficientes para implantação. Referência: notebook 05 — avaliação dos critérios e decisão de continuidade.
   [Confronto](../avaliacao.md#a-segmentacao-e-uma-tabela-de-preco-disfarcada)

As respostas acima documentam os resultados da primeira iteração. As limitações identificadas serão utilizadas para orientar os experimentos seguintes, sem antecipar resultados ainda não obtidos.

## 10 · Restrições e riscos

| Tipo | Descrição |
|:---|:---|
| **Temporal** | A base reúne atendimentos realizados entre 1999 e 2008, não representando necessariamente as práticas assistenciais, tecnologias e características atuais dos serviços de saúde. |
| **Geográfica** | Os dados são provenientes de 130 hospitais dos Estados Unidos, limitando a generalização dos resultados para outras realidades, especialmente o contexto brasileiro. |
| **Qualidade dos dados** | A base apresenta valores ausentes e registros com marcadores de ausência representados por `?`, exigindo tratamento adequado antes da modelagem. |
| **Representatividade** | A disponibilidade de informações clínicas e assistenciais varia entre os registros, podendo influenciar a caracterização dos agrupamentos. |
| **Unidade de análise** | A segmentação representa atendimentos, e não pessoas únicas. Um mesmo paciente pode aparecer em diferentes agrupamentos em episódios distintos. |
| **Metodológica** | A heterogeneidade das variáveis, suas escalas e distribuições pode afetar os algoritmos de agrupamento e exigir transformações e padronizações específicas. |
| **Metodológica** | A representação das variáveis ordinais, nominais e de ausência de exames pode influenciar as distâncias entre os registros. |
| **Metodológica** | A seleção de modelos por amostragem pode ser sensível à composição da amostra e precisa ser confrontada com testes de estabilidade e sensibilidade. |
| **Temporal / aplicação** | O atributo `destino_alta` é conhecido ao final do atendimento. Portanto, a aplicação baseada nos 22 atributos deve ser interpretada como atribuição de perfil para um atendimento concluído. |
| **Ética e privacidade** | A base contém identificadores codificados de pacientes e atendimentos. Esses campos devem ser excluídos da modelagem e tratados com cuidado. |
| **Escopo** | Os agrupamentos representam padrões identificados nos dados históricos e não constituem diagnósticos, classificações clínicas de risco ou recomendações individuais de tratamento. |
| **Aplicabilidade** | Os resultados têm finalidade acadêmica e exploratória, não devendo ser utilizados isoladamente para orientar decisões clínicas ou operacionais em hospitais reais. |

## 11 · Ação esperada por grupo

Para cada perfil de atendimentos identificado, a gestão e a equipe assistencial poderão:

1. **Caracterizar as particularidades do grupo**, considerando suas características demográficas, clínicas e assistenciais.
2. **Analisar os padrões de utilização dos serviços hospitalares**, identificando diferenças relacionadas a procedimentos, medicamentos, tempo de internação e atendimentos anteriores.
3. **Examinar a ocorrência histórica de reinternações**, verificando possíveis diferenças entre os agrupamentos.
4. **Subsidiar discussões sobre a organização do cuidado**, considerando as características e os padrões identificados em cada grupo.
5. **Consultar e comparar as informações produzidas pela análise**, por meio de uma aplicação interativa, caso sua implementação seja concluída.
   
As ações institucionais decorrentes dos agrupamentos ainda não estão definidas. O projeto pretende fornecer informações para apoiar essas discussões, não estabelecer previamente condutas clínicas ou políticas assistenciais específicas.

A primeira iteração não demonstrou diferenças práticas suficientes nos padrões de utilização ou reinternação para justificar recomendações operacionais específicas por perfil. Assim, os grupos atuais devem ser tratados como resultados exploratórios, e não como segmentos com políticas assistenciais próprias.

> Se os agrupamentos não oferecerem informações que ampliem a compreensão dos atendimentos ou não puderem subsidiar discussões sobre a organização dos serviços, sua utilidade institucional será limitada.

---

## Revisões do Canvas

As ações institucionais decorrentes dos agrupamentos ainda não estão definidas. O projeto pretende fornecer informações para apoiar essas discussões, não estabelecer previamente condutas clínicas ou políticas assistenciais específicas.

### Revisões do Canvas

| Encontro | O que mudou | Motivo |
|---:|:---|:---|
| **1** | Versão inicial do Canvas. | Formulação do problema, identificação da base e definição preliminar dos objetivos. |
| **2** | Unidade de análise definida como atendimento hospitalar; reinternação mantida como informação externa; critérios técnicos formulados sem estabelecer limites arbitrários para a silhueta ou o tamanho dos grupos. | Decisões consolidadas durante a compreensão dos dados e a preparação para a modelagem. |
| **3** | Seleção de 22 atributos e representação em 51 *features*; inclusão das transformações e dos artefatos persistidos no registro do projeto. | Resultados dos notebooks `02` e `03`. |
| **4** | Inclusão dos resultados de comparação de algoritmos, da seleção do BIRCH no notebook `04.0`, da comparação complementar com K-Means no `04.1`, das análises de PCA e UMAP e das regras de associação. | Resultados dos notebooks `04.0`, `04.1`, `04.2` e `04.3`. |
| **5** | Inclusão da caracterização dos três perfis, dos resultados de avaliação, das limitações da primeira solução e da decisão de iterar mais. | Resultados do notebook `05`. Os critérios operacionais foram registrados como adotados na avaliação, sem atribuí-los retroativamente à formulação inicial do negócio. |

O Canvas deve continuar sendo revisado conforme as novas evidências. A próxima versão deverá registrar os resultados da segunda iteração, caso ela seja executada, e as mudanças efetivamente realizadas na solução.

Um Canvas que não muda entre encontros é sinal de que ninguém o consultou.

