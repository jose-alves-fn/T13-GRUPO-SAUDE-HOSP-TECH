# Canvas do Problema

> Documento de definição e rastreabilidade do projeto. Registra o contexto, a necessidade que motiva a análise, os objetivos, os critérios de sucesso e as decisões esperadas a partir dos resultados.

**Equipe:** Projeto acadêmico · **Trilha:** Ciência de Dados aplicada à Saúde ·
**Versão:** 1.1 · **Data:** 10/12/2026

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
| **Perfis de atendimentos identificados e caracterizados** | Todos os agrupamentos selecionados devem possuir descrição compreensível de suas características demográficas, clínicas e assistenciais. |
| **Padrões de utilização hospitalar compreendidos** | Apresentar e comparar indicadores de utilização dos serviços entre os perfis identificados. |
| **Reinternações históricas contextualizadas** | Apresentar a distribuição da situação de reinternação entre os perfis, permitindo investigar possíveis diferenças entre os grupos. |
| **Informações disponibilizadas à gestão e à equipe assistencial** | Disponibilizar uma aplicação interativa para consultar e comparar os perfis identificados. |
| **Resultados interpretáveis** | Apresentar agrupamentos com características suficientemente distintas e compreensíveis para subsidiar discussões sobre a população atendida e a organização do cuidado. |

## 5 · Meta de mineração

**Agrupamento (segmentação)** como tarefa principal de mineração de dados, utilizando técnicas de aprendizado não supervisionado para identificar perfis de atendimentos hospitalares com características demográficas, clínicas e assistenciais semelhantes.

A análise buscará caracterizar os agrupamentos identificados e investigar diferenças entre eles nos padrões históricos de utilização dos serviços hospitalares.

A variável **situação de reinternação** será utilizada como informação externa para caracterizar e comparar os agrupamentos, não como variável de entrada do modelo.

**Não é um projeto de previsão ou classificação supervisionada**. O objetivo não é prever a reinternação de um atendimento, mas identificar e compreender perfis distintos nos registros analisados.

## 6 · Critério de sucesso técnico

| Critério | Como será avaliado | Peso |
|:---|:---|:---|
| **Número de agrupamentos** | Comparação de diferentes quantidades de grupos, considerando qualidade e interpretabilidade. | Crítico |
| **Qualidade da separação** | Métricas de avaliação de agrupamentos, como *Silhouette Score*, interpretadas de acordo com a estrutura dos dados e o algoritmo. | Crítico |
| **Coerência dos agrupamentos** | Análise das características demográficas, clínicas e assistenciais de cada grupo. | Crítico |
| **Distribuição dos registros** | Verificação de grupos excessivamente pequenos ou concentrados, considerando sua possibilidade de interpretação. | Crítico |
| **Estabilidade dos agrupamentos** | Investigação da consistência dos resultados diante de variações nos dados ou na configuração da modelagem, caso implementada. | Não crítico |
| **Atribuição de novos atendimentos** | Verificação da capacidade de aplicar o modelo treinado e o pré-processador a um novo registro. | Não crítico |

Um critério crítico não atendido deverá ser considerado na decisão sobre a adequação da solução para a finalidade proposta. A avaliação deverá considerar o conjunto de evidências, e não apenas o resultado de uma métrica isolada.

A Silhouette Score será utilizada sem estabelecer antecipadamente um limite mínimo arbitrário. O tamanho dos grupos também será avaliado em função da possibilidade de caracterização e interpretação, sem exigir que todos representem uma proporção fixa da população.

A atribuição de novos atendimentos é uma funcionalidade da aplicação, mas não deve ser confundida com a qualidade da segmentação.

## 7 · Entidade de análise

**Unidade de análise definida: atendimento hospitalar.**

Cada linha da base representa um atendimento. Um mesmo paciente pode aparecer em diferentes registros e, consequentemente, pode estar associado a agrupamentos distintos em atendimentos diferentes.

A base original contém 101.766 registros de atendimentos hospitalares, correspondentes a 71.518 pacientes distintos.

A escolha foi mantida durante a preparação dos dados porque preserva as características de cada episódio hospitalar, sem exigir a consolidação de múltiplos atendimentos em um único perfil individual.

O identificador do paciente foi preservado na base tratada para permitir verificações posteriores sobre a distribuição dos atendimentos de uma mesma pessoa entre os agrupamentos. Entretanto, os identificadores não são utilizados como atributos de entrada do modelo.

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

A base tratada após a etapa de preparação contém 99.340 atendimentos, com 26 colunas, incluindo atributos, identificadores e variáveis reservadas à caracterização.

## 9 · Perguntas orientadas a dados (SMART)

1. **Quais perfis de atendimentos podem ser identificados a partir das características demográficas, clínicas e assistenciais, utilizando técnicas de agrupamento?** 
   → **<span style="color: red;">A resposta será obtida na etapa de modelagem, mediante comparação de diferentes algoritmos e configurações. </span>**
   [A escolha do modelo](../modelagem.md#a-escolha-do-modelo)

2. **Quais características distinguem os agrupamentos identificados?** 
   → **<span style="color: red;">A resposta será construída pela caracterização dos grupos, considerando faixa etária, sexo, raça, diagnósticos, medicamentos, procedimentos e outras características dos atendimentos. </span>**
   [Leitura de negócio](../avaliacao.md#quanto-vale-cada-segmento)

3. **Como os padrões de utilização dos serviços hospitalares variam entre os agrupamentos?** 
   → **<span style="color: red;">A resposta será investigada pela comparação de indicadores como tempo de internação, quantidade de procedimentos, medicamentos e utilização anterior de serviços. </span>** [Regras de associação](../modelagem.md#regras-de-associacao)

4. **A ocorrência histórica de reinternação apresenta diferenças entre os agrupamentos?** 
   → **<span style="color: red;">A resposta será investigada pela comparação da distribuição da situação de reinternação entre os grupos, utilizando essa variável como informação externa à modelagem.  </span>** [DBSCAN](../modelagem.md#por-que-dbscan-e-mean-shift-falharam)

5. **Os agrupamentos apresentam qualidade e interpretabilidade suficientes para subsidiar a compreensão dos perfis identificados?**
   → **<span style="color: red;">A resposta será construída com métricas de qualidade do agrupamento, análise da distribuição dos registros e interpretação das características de cada grupo.</span>**
   [Confronto](../avaliacao.md#a-segmentacao-e-uma-tabela-de-preco-disfarcada)

   As respostas serão documentadas nas etapas de modelagem e avaliação, com referência aos procedimentos e resultados correspondentes.

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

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
5. **Acompanhar os perfis por meio da aplicação interativa**, permitindo consultar e comparar as informações produzidas pela análise.
   
> Se os agrupamentos não oferecerem informações que ampliem a compreensão dos atendimentos ou não puderem subsidiar discussões sobre a organização dos serviços, sua utilidade institucional será limitada.

As ações institucionais decorrentes dos agrupamentos ainda não estão definidas. O projeto pretende fornecer informações para apoiar essas discussões, não estabelecer previamente condutas clínicas ou políticas assistenciais específicas.

**<span style="color: red;">As ações por segmento ainda não foram definidas: os três segmentos têm perfil, mas não
política — ver</span>** [Os três segmentos](../modelagem.md#os-tres-segmentos).

**<span style="color: red;">Texto entre vermelho provisório, usado na edição do documento</span>**

---

## Revisões do Canvas

As ações institucionais decorrentes dos agrupamentos ainda não estão definidas. O projeto pretende fornecer informações para apoiar essas discussões, não estabelecer previamente condutas clínicas ou políticas assistenciais específicas.

### Revisões do Canvas

| Encontro | O que mudou | Motivo |
|:---|:---|:---|
| **1** | Versão inicial do Canvas. | Formulação do problema, identificação da base e definição preliminar dos objetivos. |
| **2** | Unidade de análise definida como atendimento hospitalar; reinternação mantida como informação externa; critérios técnicos mantidos sem limites arbitrários. | Decisões consolidadas durante a compreensão dos dados e a preparação para a modelagem. |
| **3** | Seleção de 22 atributos e representação em 51 *features*; inclusão das transformações e dos artefatos persistidos no registro do projeto. | Resultados dos notebooks 02 e 03. |

Um Canvas que não muda entre encontros é sinal de que ninguém o consultou.

