# Segmentação de perfis de pacientes com diabetes — Diabetes 130-US Hospitals

## Introdução

A base Diabetes 130-US Hospitals for Years 1999–2008, disponibilizada pelo UCI Machine Learning Repository, reúne **101.766 registros de atendimentos hospitalares**, referentes a 71.518 pacientes, em 130 hospitais dos Estados Unidos, entre 1999 e 2008. Os registros apresentam informações demográficas, clínicas e administrativas, incluindo diagnósticos, procedimentos realizados, medicamentos prescritos, duração da internação e ocorrência de reinternação.

Apesar da diversidade de informações disponíveis, os registros não apresentam uma classificação prévia dos pacientes segundo seus perfis clínicos e assistenciais. Isso abre espaço para investigar se existem grupos com características semelhantes, identificáveis a partir dos padrões presentes nos dados.

O objetivo deste projeto é desenvolver uma estratégia de **segmentação de perfis utilizando técnicas de aprendizado não supervisionado**, buscando identificar agrupamentos que representem diferentes características demográficas, clínicas e padrões de utilização dos serviços hospitalares por pessoas com diabetes. A questão central é: **quais perfis podem ser identificados a partir das características demográficas, clínicas e assistenciais dos pacientes, e o que distingue esses grupos?**

O trabalho envolverá etapas de compreensão e preparação dos dados, análise exploratória, aplicação e avaliação de algoritmos de agrupamento e interpretação dos segmentos encontrados. Como produto final, será desenvolvida uma aplicação com Streamlit que permitirá explorar os perfis identificados e informar características de um novo caso para que o modelo indique a qual agrupamento ele pertence. A aplicação também possibilitará comparar os grupos quanto às suas características e à distribuição histórica de reinternação.

!!! success "O resultado"
    Seção a ser preenchida após a conclusão da modelagem e avaliação dos agrupamentos.

    Serão apresentados os algoritmos avaliados, os critérios utilizados para selecionar a solução final, as características dos grupos identificados e os principais resultados da avaliação.

    A entrega operacional será uma aplicação de identificação e exploração de perfis de pacientes, que utilizará o modelo treinado e os arquivos produzidos nas etapas anteriores do projeto.

## Dados do projeto

A base utilizada é a **Diabetes 130-US Hospitals for Years 1999–2008**, disponibilizada pelo **UCI Machine Learning Repository**. O conjunto reúne 101.766 registros de atendimentos hospitalares, correspondentes a 71.518 pacientes distintos, realizados em 130 hospitais dos Estados Unidos entre 1999 e 2008. A base original contém 50 variáveis que descrevem características demográficas, informações clínicas, diagnósticos, procedimentos, medicamentos e aspectos administrativos dos atendimentos.

A diversidade de atributos permite investigar diferentes dimensões do cuidado hospitalar relacionado ao diabetes, tornando a base adequada à aplicação de técnicas de **aprendizado não supervisionado**, com o propósito de identificar padrões e agrupar observações com características semelhantes.

!!! tip "Por que esta base, e não outra"
    A base foi originalmente utilizada em pesquisas sobre a qualidade do atendimento hospitalar a pacientes com diabetes e a ocorrência de reinternações. Este projeto propõe uma abordagem complementar: em vez de utilizar a reinternação como variável-alvo para desenvolver um modelo de previsão, busca identificar agrupamentos que emergem das características demográficas, clínicas e assistenciais presentes nos dados.

    Assim, o foco deixa de ser exclusivamente a previsão de reinternação e passa a ser a descoberta de perfis e padrões entre os pacientes atendidos. A informação sobre reinternação poderá ser utilizada posteriormente para caracterizar e comparar os grupos identificados, sem participar da formação dos agrupamentos.

<span style="color:red">**Uma particularidade importante da base: atendimentos e pacientes.**

A base contém 101.766 atendimentos, mas apenas 71.518 pacientes distintos. Isso significa que um mesmo paciente pode aparecer em diferentes registros, pois pode ter passado por mais de um atendimento hospitalar durante o período analisado. Por essa razão, precisamos definir qual será a unidade de análise da segmentação:

- **Segmentação de atendimentos**: cada linha representa um atendimento hospitalar. Um mesmo paciente pode aparecer em diferentes grupos, caso seus atendimentos apresentem características distintas.

- **Segmentação de pacientes**: os registros de cada pessoa são consolidados para construir um perfil individual. Nesse caso, cada paciente aparece uma única vez, exigindo critérios específicos para agregar suas informações clínicas e assistenciais.

IMPORTANTE: Há apenas uma observação que considero importante: a proposta de segmentar pacientes não significa simplesmente agrupar os registros pelo identificador e eliminar duplicidades. Precisaremos definir como resumir o histórico de cada pessoa, especialmente medicamentos, diagnósticos, atendimentos anteriores e reinternações.

### Levantamento inicial

!!! info "Tipo do projeto"
    - [ ] Análise exploratória
    - [ ] Modelo preditivo
    - [ ] Modelo de classificação
    - [x] Modelo de agrupamento
    - [ ] Detecção de anomalias

### Nível de acesso

!!! warning "Confidencialidade"
    - [x] Público
    - [ ] Interno (toda a organização)
    - [ ] Restrito (apenas a área requisitante)

### Objetivos de negócio

!!! quote ""
    <span style="color:red">**Necessário decidir qual a abordagem, se por atendimento ou se por paciente**</span>

    **1. Identificar perfis de pacientes com diabetes**, utilizando técnicas de aprendizado não supervisionado para agrupar indivíduos com características demográficas, clínicas e assistenciais semelhantes.

    **2. Caracterizar os agrupamentos identificados**, descrevendo suas principais características clínicas e padrões de utilização dos serviços hospitalares, em linguagem compreensível e orientada à interpretação dos resultados.

    **3. Investigar diferenças na ocorrência de reinternação entre os perfis**, utilizando essa informação como elemento externo de caracterização dos grupos, sem incorporá-la à formação dos agrupamentos.

    **4. Desenvolver um mecanismo de identificação de perfis**, permitindo que um usuário informe características de um paciente e obtenha, por meio do modelo treinado, o agrupamento ao qual esse perfil é atribuído.

    **5. Disponibilizar os resultados em uma aplicação interativa**, desenvolvida com Streamlit, permitindo que profissionais e gestores de saúde explorem os perfis identificados, comparem suas características e consultem padrões históricos de utilização hospitalar e reinternação, como subsídio à compreensão da população atendida e à discussão de estratégias de organização do cuidado.

Observação momentânea: o projeto ganha mais utilidade quando a segmentação é tratada como instrumento de conhecimento sobre a população atendida, e não como uma ferramenta que simplesmente classifica pacientes. A atribuição de um novo caso pode continuar na aplicação, mas deve ser uma funcionalidade secundária, não a justificativa principal do projeto.

Os critérios de aceite de cada objetivo estão em
[Critérios de sucesso](criterios-sucesso.md), e o confronto entre o prometido e o
entregue está em [Avaliação dos resultados](avaliacao.md).

## Os três segmentos

Os segmentos são nomeados de A a C, para cada tipo de paciente. 

| Perfil | Nº de pacientes | % da população | Características predominantes | Reinternação |
|:--|--:|--:|--:|:--|
| **A** | A definir | A definir | A definir após a modelagem | A definir |
| **B** | A definir | A definir | A definir após a modelagem | A definir |
| **C** | A definir | A definir | A definir após a modelagem | A definir |

Não estou propondo três grupos como decisão. A quantidade dependerá dos resultados da modelagem.

Também podemos incluir indicadores como:

- Faixa etária predominante;
- Quantidade de diagnósticos;
- Quantidade de medicamentos;
- Tempo de internação;
- Utilização anterior de serviços hospitalares;
- Distribuição de reinternação.

## Como reproduzir

```bash
uv sync                    # cria o ambiente a partir do uv.lock
uv run invoke ingestao     # baixa a base e materializa data/raw com manifesto
uv run invoke notebooks    # os notebooks 00 a 07, do dicionário à implantação
uv run invoke app          # a aplicação, em http://localhost:8501
uv run invoke docs         # este site, em http://127.0.0.1:8000
```

A semente do projeto é **42**. Nada precisa ser baixado à mão, e nada depende de
credencial.

## Sobre o projeto

### Histórico do documento

| Data       | Versão | Descrição                   | Autor         |
| :--------- | :----- | :-------------------------- | :------------ |
| 26/11/2026 | 1.0    | Versão inicial do documento | José Alves |
| 02/12/2026 | 1.1    | Definição dos objetivos de negócio | José Alves |

### Dados do solicitante

``` mermaid
flowchart TD
    id1[Direção Hospitalar] --o id2[Gestão Assistencial]
    id1 --o id3[Gestão da Informação /Tecnologia]
    id2 --o id4[Equipe Multiprofissional de Saúde]
```

| Nome                      | Cargo / Função                | Responsabilidade  | E-mail            |
| :------------------------ | :---------------------------- | :---------------- | :---------------- |
| Direção Hospitalar        | Patrocinadora do projeto      | Reconhecer a relevância institucional da análise e seus possíveis subsídios ao planejamento hospitalar. | direcao@hospital.exemplo |
| Gestão Assistencial       | Solicitante da solução        | Identificar necessidades de compreensão dos perfis de pacientes com diabetes e dos padrões de utilização dos serviços hospitalares. | gestao.assistencial@hospital.exemplo |
| Equipe Multiprofissional de Saúde      | Usuária dos resultados   | Consultar e interpretar os perfis identificados, considerando suas características clínicas e assistenciais. | equipe.multiprofissional@hospital.exemplo |
| Gestão da Informação / Tecnologia      | Apoio técnico   | Consultar e interpretar os perfis identificados, considerando suas características clínicas e assistenciais. | tecnologia.informacao@hospital.exemplo |

### Dados da equipe técnica

| Nome               | Cargo / Função        | E-mail            |
| :----------------- | :-------------------- | :---------------- |
| José Alves Fereira Neto (2650748) | Analista de Negócios  | josealvesfn@gmail.com |
| Membro da equipe 2 | Engenheiro de Dados   | email@exemplo.com |
| Membro da equipe 3 | Cientista de Dados    | email@exemplo.com |

!!! note "Sobre este repositório"
    Este é um **projeto de demonstração** da disciplina *Método de Aprendizado Não
    Supervisionado*, construído a partir do
    [`project-template`](https://github.com/jose-alves-fn/T13-GRUPO-SAUDE-HOSP-TECH.git). A instituição hospitalar apresentada na documentação é fictícia; os dados utilizados são reais e provenientes da base pública [Diabetes 130-US Hospitals for Years 1999–2008](https://archive.ics.uci.edu/dataset/296/diabetes+130+us+hospitals+for+years+1999+2008).

    O objetivo é demonstrar o ciclo de desenvolvimento de um projeto de ciência de dados, desde a compreensão e preparação dos dados até a aplicação de técnicas de agrupamento, interpretação dos resultados e disponibilização de uma aplicação interativa.
