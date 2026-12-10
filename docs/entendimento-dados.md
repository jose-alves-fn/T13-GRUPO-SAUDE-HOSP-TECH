# Entendimento dos dados

Esta página responde a três perguntas sobre o conjunto utilizado no projeto: **o que existe, em que condições os dados se encontram e o que essas características permitem ou limitam** diante dos objetivos de segmentação dos atendimentos hospitalares.

## Dados iniciais

Os dados vêm do conjunto Diabetes 130-US Hospitals for Years 1999–2008, descrito em Fonte de dados.

A apuração desta etapa está documentada nos notebooks:

- 00-dicionario-dados: identificação, classificação e descrição das variáveis, incluindo seus tipos e escalas;
- 01-analise-exploratoria: exploração das distribuições, investigação de valores ausentes, análise de valores discrepantes e estudo de associações entre variáveis.

> Os arquivos auxiliares dicionario.csv e escala.csv apoiam a interpretação e a documentação das variáveis. Eles não substituem o arquivo original nem representam uma fonte adicional de atendimentos.

## Descrição dos dados

### Grão

Cada linha representa um atendimento hospitalar, identificado por `encounter_id`. O identificador `patient_nbr` permite reconhecer os diferentes atendimentos pertencentes a um mesmo paciente.

| Conferência | Resultado |
|:---|:---|
| **Linhas** | 101.766 |
| **Pacientes distintos** | 71.518 |
| **Hospitais de origem** | 130 |
| **Variáveis originais** | 50 |
| **Período** | 1999–2008 |
| **Unidade de análise** | Atendimento hospitalar |

A chave do atendimento identifica registros individuais, mas a chave do paciente não é única: uma pessoa pode aparecer em diferentes linhas por ter passado por mais de uma internação.

Essa distinção é fundamental para o projeto. A segmentação será realizada sobre os atendimentos, e não sobre pacientes únicos. Portanto, um mesmo paciente poderá ter atendimentos associados a grupos diferentes.

### Grupos de colunas

As 50 variáveis originais podem ser organizadas nas seguintes dimensões de informação:

| Dimensão | Exemplos de variáveis |
|:---|:---|
| **Identificação** | `encounter_id`, `patient_nbr` |
| **Características demográficas** | `race`, `gender`, `age` |
| **Admissão e alta** | `admission_type_id`, `admission_source_id`, `discharge_disposition_id` |
| **Histórico de utilização** | `time_in_hospital`, `number_outpatient`, `number_emergency`, `number_inpatient` |
| **Diagnósticos** | `diag_1`, `diag_2`, `diag_3`, `number_diagnoses` |
| **Exames laboratoriais** | `max_glu_serum`, `A1Cresult` |
| **Procedimentos e medicamentos** | `num_lab_procedures`, `num_procedures`, `num_medications` |
| **Tratamento do diabetes** | Variáveis individuais de medicamentos, `change`, `diabetesMed` |
| **Reinternação** | `readmitted` |

A organização acima é analítica: na fonte, essas informações estão reunidas em uma única tabela.

### Cobertura frente aos objetivos do projeto

| Requisito vindo dos objetivos | Situação | Evidência na origem |
|:---|:---|:---|
| **Características demográficas dos atendimentos** | Atendida | Idade, sexo e raça |
| **Informações clínicas e diagnósticas** | Atendida | Diagnósticos, exames e medicamentos |
| **Padrões de utilização hospitalar** | Atendida | Tempo de internação, procedimentos, medicamentos e atendimentos anteriores |
| **Histórico de reinternação** | Atendida | Variável `readmitted`, reservada à caracterização dos grupos |
| **Identificação de pacientes com múltiplos atendimentos** | Atendida | Identificadores de atendimento e paciente |
| **Evolução clínica detalhada ao longo do tempo** | Limitada | A base registra atendimentos, mas não oferece uma trajetória clínica longitudinal completa |
| **Representação atual da realidade hospitalar brasileira** | Não atendida | Dados históricos de hospitais dos Estados Unidos, de 1999 a 2008 |

A base oferece atributos de diferentes dimensões para investigar perfis de atendimentos. Entretanto, não contém todos os elementos necessários para reconstruir a trajetória clínica completa de cada paciente ou generalizar os resultados para outros contextos de saúde.

## Qualidade dos dados

### Valores sentinela

Na base original, a ausência de informação nem sempre é representada por um valor nulo convencional. Algumas variáveis categóricas utilizam ? para indicar informação não disponível. A variável gender, por sua vez, apresenta a categoria Unknown/Invalid.

Essas representações precisam ser reconhecidas antes das análises, para que não sejam interpretadas como categorias válidas de pacientes ou atendimentos.

| Representação | Onde aparece | Tratamento adotado |
|:---|:---|:---|
| `?` | `race`, `weight`, `payer_code`, `medical_specialty`, `diag_1`, `diag_2`, `diag_3` | Conversão para `NaN` |
| `Unknown/Invalid` | `gender` | Conversão para `NaN` |

### Mapa da ausência

A exploração identificou diferenças importantes na quantidade de valores ausentes entre as variáveis.

A exploração identificou diferenças importantes na quantidade de valores ausentes entre as variáveis.

| Variável | Ausências | % | Observação |
|:---|---:|---:|:---|
| `weight` | 98.569 | 96,86% | Ausência muito elevada |
| `max_glu_serum` | 96.420 | 94,75% | Resultado de exame ausente |
| `A1Cresult` | 84.748 | 83,28% | Resultado de exame ausente |
| `medical_specialty` | 49.949 | 49,08% | Ausência elevada e muitas categorias |
| `payer_code` | 40.256 | 39,56% | Informação de pagamento |
| `race` | 2.273 | 2,23% | Ausência relativamente baixa |
| `diag_3` | 1.423 | 1,40% | Diagnóstico secundário |
| `diag_2` | 358 | 0,35% | Diagnóstico secundário |
| `diag_1` | 21 | 0,02% | Diagnóstico principal |

!!! warning "Ausência não tem o mesmo significado em todas as variáveis"
A proporção de valores ausentes, isoladamente, não determina se uma variável deve ser removida ou imputada.

> No caso de `weight`, a ausência de 96,86% torna pouco defensável a imputação de valores que não foram registrados. Já nas variáveis de exames, a ausência pode representar que a medição não foi realizada durante o atendimento. Essa distinção foi considerada na etapa de preparação.

A análise também identificou três registros com gender igual a Unknown/Invalid. Na preparação, esses registros foram removidos, em razão da pequena quantidade de casos e da necessidade de manter essa informação para a caracterização dos atendimentos.

### Achados que mudam a análise

1. **Ausência muito elevada em algumas variáveis**. weight, max_glu_serum e A1Cresult apresentam proporções de ausência superiores a 80%.
→ Consequência: a preparação precisa distinguir variáveis pouco informativas por ausência excessiva daquelas em que a ausência pode carregar informação sobre a realização de exames. 

2. **Categorias com cardinalidade elevada**. Os três campos de diagnóstico apresentam centenas de códigos distintos. As variáveis individuais de medicamentos também possuem diferentes categorias de utilização.
→ Consequência: a utilização direta dessas categorias poderia produzir uma representação muito extensa. A preparação agrupa diagnósticos em categorias mais amplas e resume os medicamentos em indicadores e contagens.

3. **Variáveis constantes**. examide e citoglipton apresentam apenas a categoria No em todos os registros.
→ Consequência: essas variáveis não oferecem variação para distinguir atendimentos e são removidas na preparação.

4. **Distribuições assimétricas nas variáveis de contagem.** Algumas variáveis apresentam grande concentração de zeros e poucos registros com valores elevados.
→ Consequência: valores extremos não devem ser removidos automaticamente. No pré-processamento, seis variáveis com assimetria superior a 1 receberam transformação log1p antes da normalização.

5. **Associações entre variáveis de utilização e tratamento**. A exploração identificou relações entre quantidade de medicamentos, tempo de internação e procedimentos realizados.
→ Consequência: essas relações devem ser consideradas na interpretação dos agrupamentos, pois diferentes atributos podem representar aspectos relacionados de um mesmo atendimento.

6. **A reinternação é uma informação externa à segmentação**. A variável readmitted descreve uma situação posterior ao atendimento e não deve participar da formação dos grupos.
→ Consequência: será utilizada apenas para comparar a distribuição histórica de reinternação entre os grupos depois da modelagem.

### Associações entre variáveis

A análise exploratória também investigou relações entre variáveis numéricas e categóricas, buscando identificar possíveis redundâncias e padrões relevantes para a preparação.

| Par de variáveis | Cramér's V |
|:---|---:|
| **Uso de medicação para diabetes × alteração da medicação** | 0,506 |
| **Tipo de admissão × origem da admissão** | 0,343 |

Essas associações ajudam a compreender a relação entre características dos atendimentos e orientam a avaliação de possíveis redundâncias na seleção dos atributos.

### Correspondência entre raça e faixa etária

Essas associações ajudam a compreender a relação entre características dos atendimentos e orientam a avaliação de possíveis redundâncias na seleção dos atributos.

Correspondência entre raça e faixa etária

A Análise de Correspondência foi utilizada para explorar a relação entre race e age.

A primeira dimensão explicou 97,63% da inércia, enquanto a segunda explicou 1,43%. Juntas, as duas dimensões acumularam 99,05%.

Esse resultado indica que a associação entre as categorias foi representada predominantemente pela primeira dimensão. Entretanto, a interpretação deve considerar a existência de frequências esperadas baixas em algumas combinações de categorias.

## Dimensões-chave

#### Variáveis de utilização hospitalar

As variáveis de utilização são especialmente relevantes para o objetivo de compreender a heterogeneidade dos atendimentos.

Entre elas estão:

- time_in_hospital: dias de permanência;
- num_lab_procedures: procedimentos laboratoriais;
- num_procedures: procedimentos realizados;
- num_medications: medicamentos administrados;
- number_outpatient: atendimentos ambulatoriais anteriores;
- number_emergency: atendimentos de emergência anteriores;
- number_inpatient: internações anteriores.

As distribuições dessas variáveis apresentam diferentes graus de assimetria e concentração de zeros. Por isso, sua utilização na modelagem exige atenção à escala e à influência dos valores extremos.

#### Diagnósticos

Os três campos de diagnóstico apresentam grande quantidade de códigos distintos. Essa cardinalidade dificulta a utilização direta dos códigos em uma representação baseada em distância.

Na preparação, os códigos CID-9 são agrupados em nove categorias gerais:

- Diabetes;
- Circulatório;
- Respiratório;
- Digestivo;
- Geniturinário;
- Neoplasias;
- Musculoesquelético;
- Lesões e envenenamentos;
- Outros.

O agrupamento **reduz a quantidade** de categorias e preserva uma descrição clínica mais abrangente dos diagnósticos. Essa redução, por outro lado, implica perda de distinções entre códigos mais específicos.

#### Medicamentos para diabetes

A base apresenta 21 variáveis relacionadas a medicamentos para diabetes, com categorias como No, Steady, Up e Down.

A frequência de utilização é bastante desigual. A insulina aparece em 52.964 atendimentos (53,32%), enquanto diversos medicamentos apresentam frequências muito baixas.

Essa distribuição motivou a construção de variáveis derivadas na preparação, como a quantidade de medicamentos para diabetes utilizados e indicadores de uso de insulina e metformina.

#### Reinternação

| Valor original | Interpretação |
|:---|:---|
| `NO` | Não houve reinternação registrada |
| `<30` | Reinternação em menos de 30 dias |
| `>30` | Reinternação após 30 dias |

Essa variável é relevante para a caracterização dos agrupamentos, mas não será utilizada como atributo de entrada do algoritmo. A intenção é verificar se os grupos formados a partir das demais características apresentam distribuições diferentes de reinternação, sem transformar o projeto em uma tarefa de classificação ou previsão.

## Limitações

### Limitações

| Limitação | Objetivo afetado | Consequência para o projeto |
|:---|:---|:---|
| **Base histórica, de 1999 a 2008** | Todos | Os padrões encontrados não representam necessariamente a realidade hospitalar atual. |
| **Hospitais dos Estados Unidos** | Todos | Os resultados não podem ser generalizados automaticamente para hospitais brasileiros. |
| **Ausência elevada em algumas variáveis** | Caracterização dos atendimentos | Algumas informações, como peso e resultados de exames, têm cobertura limitada. |
| **Diagnósticos agrupados em categorias amplas** | Caracterização clínica | A redução de cardinalidade facilita a análise, mas elimina distinções entre códigos específicos. |
| **Pacientes com múltiplos atendimentos** | Segmentação | A unidade de análise é o atendimento; um mesmo paciente pode aparecer em diferentes grupos. |
| **Informações de reinternação externas ao modelo** | Comparação dos grupos | A distribuição de reinternação permite caracterização, mas não previsão ou inferência causal. |
| **Ausência de trajetória clínica longitudinal completa** | Compreensão da evolução dos pacientes | Os registros não permitem reconstruir integralmente a evolução clínica de cada pessoa. |

As limitações da fonte devem acompanhar a interpretação dos resultados em todas as etapas seguintes. A segmentação busca identificar padrões presentes nos atendimentos registrados, não estabelecer perfis clínicos universais ou produzir recomendações assistenciais.