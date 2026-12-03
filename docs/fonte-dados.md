# Fonte de dados

Esta página descreve a origem dos dados utilizados no projeto, sua organização, as características do conjunto original, o grão de cada registro e os procedimentos de obtenção e utilização da base.

## Origem

O projeto utiliza o conjunto de dados **Diabetes 130-US Hospitals for Years 1999–2008**, disponibilizado pelo **UCI Machine Learning Repository**.

A base reúne registros de atendimentos hospitalares de pacientes com diabetes, provenientes de 130 hospitais dos Estados Unidos, abrangendo o período de 1999 a 2008. O conjunto contempla informações demográficas, clínicas e administrativas, incluindo diagnósticos, exames laboratoriais, medicamentos, procedimentos e utilização dos serviços hospitalares.

Os dados foram originalmente apresentados no estudo de Strack et al. (2014), que investigou a utilização de modelos de mineração de dados para analisar a readmissão hospitalar de pacientes com diabetes.

O conjunto está disponível para consulta e download no endereço:

https://archive.ics.uci.edu/dataset/296/diabetes+130+us+hospitals+for+years+1999+2008

!!! quote "Referência bibliográfica"

    Strack, B., DeShazo, J. P., Gennings, C., Olmo, J. L., Ventura, S., Cios, K. J., & Clore, J. N. (2014). Impact of HbA1c Measurement on Hospital Readmission Rates: Analysis of 70,000 Clinical Database Patient Records. **BioMed Research International**, 2014, 781670.

    https://doi.org/10.1155/2014/781670

!!! warning "Limitações de uso e interpretação"

    A base reúne dados históricos de hospitais dos Estados Unidos, referentes ao período de 1999 a 2008. Portanto, seus resultados não representam necessariamente as práticas assistenciais, tecnologias e características atuais dos serviços de saúde.

    Embora os identificadores de pacientes e atendimentos sejam codificados, esses campos devem ser tratados com cuidado e não devem ser utilizados como variáveis de entrada na modelagem.

    Os resultados do projeto têm finalidade acadêmica e exploratória. Os agrupamentos identificados não constituem diagnósticos clínicos, classificações individuais de risco ou recomendações de tratamento.

## Extração vigente

O projeto utiliza o arquivo `diabetic_data.csv`, obtido por download no UCI Machine Learning Repository e armazenado localmente no diretório `data/raw/`.

A versão utilizada corresponde ao conjunto de dados Diabetes 130-US Hospitals for Years 1999–2008, disponibilizado pelo repositório UCI.

A base original é carregada diretamente para análise por meio da biblioteca `pandas`, sem conversão intermediária para outro formato na etapa de leitura utilizada na exploração dos dados.

## As 50 variáveis por dimensão de análise

O conjunto original possui **50 variáveis**, que contemplam diferentes aspectos dos atendimentos hospitalares. Para facilitar sua compreensão, as variáveis podem ser organizadas em dimensões temáticas:

| Dimensão | Conteúdo |
|:---|:---|
| Identificação | Identificadores codificados do paciente e do atendimento |
| Características demográficas | Sexo, raça e faixa etária |
| Condições clínicas e diagnósticos | Diagnósticos registrados e quantidade de diagnósticos associados ao atendimento |
| Exames laboratoriais | Resultados de glicemia e hemoglobina glicada |
| Tratamentos e medicamentos | Medicamentos utilizados, alterações na medicação e indicadores de tratamento |
| Procedimentos e utilização hospitalar | Procedimentos realizados, exames, dias de internação e utilização anterior dos serviços de saúde |
| Características administrativas do atendimento | Tipo e origem da admissão, destino da alta, especialidade médica e fonte pagadora |
| Desfecho e reinternação | Situação de reinternação após o atendimento |

A classificação estatística das variáveis, conforme o dicionário utilizado na análise exploratória, está distribuída da seguinte forma:

| Tipo de variável | Quantidade |
|:---|---:|
| Nominal | 36 |
| Discreta | 8 |
| Ordinal | 4 |
| Identificador | 2 |
| **Total** | **50** |

O dicionário de dados e o arquivo de escalas utilizados como materiais auxiliares foram disponibilizados no template do projeto, elaborados pelo professor a partir das características do conjunto original.

Os arquivos correspondentes são `data/processed/dicionario.csv` e `data/processed/escala.csv`.

## Organização da origem

A base original é disponibilizada em um único arquivo CSV, sem particionamento.

A estrutura utilizada pelo projeto é:

```text
data/
├── raw/
│   └── diabetic_data.csv
└── processed/
    ├── dicionario.csv
    └── escala.csv
```

O arquivo `diabetic_data.csv` contém os registros originais utilizados nas análises. Os arquivos `dicionario.csv` e `escala.csv` são materiais auxiliares do template, utilizados para apoiar a compreensão, a classificação e o tratamento das variáveis.

Na etapa de exploração dos dados, foram criadas também três colunas descritivas derivadas, relacionadas ao tipo de admissão, ao destino da alta e à origem da admissão. Essas colunas são resultados de transformações realizadas durante a análise e não fazem parte das 50 variáveis originais da fonte.

## Caracterização geral da base

| Característica | Valor |
|:---|---:|
| Arquivo original | `diabetic_data.csv` |
| Formato | CSV |
| Registros de atendimentos | 101.766 |
| Variáveis originais | 50 |
| Pacientes distintos | 71.518 |
| Hospitais | 130 |
| Período dos registros | 1999 a 2008 |

## Grão e conteúdo

Cada linha da base original representa **um atendimento hospitalar** de um paciente com diabetes.

A base possui 101.766 registros de atendimentos e 71.518 pacientes distintos. Isso significa que um mesmo paciente pode aparecer em mais de uma linha, quando possui diferentes atendimentos registrados ao longo do período analisado.

Essa característica é relevante para a definição da entidade de análise do projeto:

- **Atendimento hospitalar:** cada registro é tratado como uma observação independente para fins de agrupamento. Um mesmo paciente pode, portanto, estar associado a diferentes agrupamentos em atendimentos distintos.
- **Paciente:** os múltiplos atendimentos de uma mesma pessoa precisam ser consolidados em um único registro, mediante critérios de agregação das informações clínicas, demográficas e assistenciais.

A escolha entre essas duas possibilidades permanece como uma decisão metodológica do projeto, pois influencia a interpretação dos agrupamentos e a forma de caracterizar os perfis identificados.

A variável `situacao_reinternacao` registra a condição de reinternação associada ao atendimento. No projeto, ela será utilizada como informação externa para caracterizar e comparar os agrupamentos, não como variável de entrada do modelo de segmentação.

## Fluxo de dados no projeto

O fluxo parte da base original disponibilizada pelo UCI e segue para as etapas de exploração, preparação, modelagem e disponibilização dos resultados na aplicação analítica.

```mermaid
flowchart TD
    A["UCI Machine Learning Repository"] --> B["data/raw/diabetic_data.csv"]
    B --> C["Exploração dos dados<br/>EDA"]
    C --> D["Preparação dos dados"]
    D --> E["Modelagem<br/>Agrupamento"]
    E --> F["Avaliação dos agrupamentos"]
    F --> G["Aplicação analítica<br/>Streamlit"]
    
    H["data/processed/dicionario.csv"] --> C
    I["data/processed/escala.csv"] --> C
    I --> D
```

O fluxo representa as etapas gerais previstas para o desenvolvimento do projeto. Os procedimentos específicos de preparação, modelagem e avaliação serão documentados nas respectivas páginas e notebooks.

## Fontes complementares

O projeto utiliza como fonte principal o conjunto de dados Diabetes 130-US Hospitals for Years 1999–2008, disponibilizado pelo UCI Machine Learning Repository.

O dicionário de dados e as escalas são materiais auxiliares provenientes do template acadêmico utilizado no desenvolvimento do projeto, não constituindo fontes independentes de registros hospitalares.

## Reprodução

A base original está armazenada localmente no diretório `data/raw/`. Sua leitura para as análises é realizada por meio da biblioteca `pandas`:

```python
# Carregando base de dados
dados = pd.read_csv('../data/raw/diabetic_data.csv')

# Carregando dicionário dos dados
dicionario = pd.read_csv('../data/processed/dicionario.csv', sep=';')

# Carregando escalas
escalas = carregar_escalas(
    caminho='../data/processed/escala.csv'
)

# Criando cópia para análise
dados = dados.copy()
```

A execução desse trecho pressupõe que os arquivos estejam disponíveis nos diretórios indicados e que as dependências e funções auxiliares utilizadas pelo projeto estejam configuradas no ambiente de execução.