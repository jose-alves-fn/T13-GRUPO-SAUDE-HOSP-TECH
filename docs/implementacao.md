# Implementação

**CRISP-DM — fase 6.** Esta etapa demonstra como os resultados da modelagem podem ser utilizados para classificar novos atendimentos hospitalares de pacientes com diabetes e apresentar as características dos perfis identificados.

A implementação desenvolvida no notebook 06 reúne três elementos:

1. **Classificação de novos atendimentos:** carrega o modelo BIRCH selecionado no notebook 04.0 e o pré-processador salvo no notebook 03.
2. **Apresentação dos resultados:** atribui um perfil ao atendimento informado e apresenta suas características, comparações com os valores típicos do grupo e a distribuição histórica de reinternação.
3. **Integração com a aplicação:** organiza as funções de validação, preenchimento de dados ausentes e classificação que poderão ser utilizadas na interface Streamlit.

!!! warning "Modelo ainda não aprovado para implantação operacional"

    A avaliação do notebook 05 recomendou **iterar mais**. O modelo não atendeu aos critérios de diferenciação dos perfis quanto à utilização dos serviços, à reinternação e à separação entre os grupos.

    Portanto, o notebook 06 demonstra como a classificação funcionaria com o modelo atual, mas seus resultados não devem ser interpretados como segmentos clinicamente validados ou como fundamento para decisões assistenciais. A integração em uma aplicação pode avançar como protótipo acadêmico, sem representar autorização para uso operacional.

## Classificação de novos atendimentos

O notebook 06 atribui um perfil a um novo atendimento em três etapas:

1. **Modelo:** carrega o modelo selecionado no notebook 04.0, por meio de `models/selecionado.json`, e o pré-processador salvo no notebook 03.
2. **Entrada:** recebe os atributos de um atendimento em unidades de interpretação direta, como faixa etária, sexo, diagnóstico, dias de internação e quantidade de procedimentos.
3. **Saída:** apresenta o perfil atribuído, suas características predominantes, a comparação dos indicadores de utilização com os valores típicos do grupo e a distribuição histórica de reinternação.

O notebook não realiza um novo treinamento. Ele utiliza os artefatos já produzidos nas etapas anteriores e verifica se permanecem consistentes:

- Reaplica o pré-processador à base tratada e compara o resultado com `diabetes_atendimentos_preprocessed.csv`, verificando a correspondência com a matriz produzida no notebook 03.
- Recarrega o modelo salvo e verifica se ele reproduz integralmente os rótulos de `perfis.csv`, obtendo **100% de concordância**.

O modelo utilizado é o **BIRCH**, com três perfis e `threshold=0.5`, cuja silhueta registrada é 0,127. A concordância de 100% é uma verificação de reprodução dos rótulos já existentes, e não uma medida de acurácia clínica ou de validade dos perfis.

### Preenchimento de informações não fornecidas

O atendimento novo pode ser informado parcialmente. Os atributos não preenchidos são completados a partir do **atendimento mais parecido da base tratada**.

A busca funciona da seguinte maneira:

- considera apenas os atendimentos que apresentam as mesmas categorias informadas pelo usuário;
- entre os candidatos, procura aquele com os valores numéricos mais próximos;
- calcula a distância a partir das diferenças absolutas, normalizadas pela amplitude observada na base;
- quando nenhum atributo numérico é informado, utiliza como referência as medianas numéricas dos candidatos.

Depois do preenchimento, os valores efetivamente informados pelo usuário prevalecem sobre os valores recuperados da base. O atendimento resultante passa pelo pré-processador original e, em seguida, pelo método `predict` do BIRCH.

Essa estratégia permite trabalhar com entradas incompletas, mas exige uma ressalva: **os valores completados são provenientes de outro atendimento e não representam informações observadas do novo caso**. Por isso, a saída identifica a origem de cada indicador como `informado` ou `completado`.

### Exemplos de classificação

Os dois exemplos executados no notebook demonstram a atribuição de novos atendimentos:

| Atendimento ilustrativo | Características informadas | Perfil atribuído |
|:---|:---|:---:|
| Atendimento 1 | Faixa etária de 70 a 80 anos, admissão de emergência, nove dias de internação e 60 procedimentos laboratoriais | **A** |
| Atendimento 2 | Faixa etária de 30 a 40 anos, admissão eletiva, dois dias de internação e oito medicamentos administrados | **B** |

Os exemplos são entradas ilustrativas utilizadas para demonstrar o funcionamento da classificação. Não constituem evidência de desempenho em atendimentos reais ou de utilidade clínica dos perfis.

## A caracterização dos perfis

O notebook calcula uma tabela de referência para cada perfil e para a base inteira. Ela reúne:

- quantidade e participação dos atendimentos;
- idade mediana aproximada;
- medianas dos indicadores de utilização;
- proporção de atendimentos com uso de insulina e alteração de medicação;
- diagnóstico principal mais frequente;
- distribuição histórica de reinternação (`NO`, `>30` e `<30`).

A idade é aproximada pelo ponto médio da faixa etária, não sendo uma idade individual observada.

### Características dos perfis

| Indicador | Perfil A | Perfil B | Perfil C | Base inteira |
|:---|---:|---:|---:|---:|
| Atendimentos | 55.340 | 36.650 | 7.350 | 99.340 |
| Participação | 55,7% | 36,9% | 7,4% | 100% |
| Idade mediana aproximada | 65 | 65 | 65 | 65 |
| Dias de internação (mediana) | 4 | 4 | 3 | 4 |
| Procedimentos laboratoriais (mediana) | 48 | 39 | 26 | 44 |
| Procedimentos (mediana) | 0 | 1 | 1 | 1 |
| Medicamentos administrados (mediana) | 0 | 1 | 1 | 1 |
| Alteração de medicação | 55% | 52% | 48% | 53% |
| Diagnóstico principal mais frequente | Circulatório | Circulatório | Circulatório | Circulatório |

As características predominantes também são calculadas em relação à base inteira. Para as variáveis numéricas, o notebook utiliza diferenças padronizadas em desvios-padrão; para as variáveis categóricas, utiliza o *lift*, que compara a proporção de uma categoria no perfil com sua proporção na base.

Os resultados destacam:

- **Perfil A:** maior presença de atendimentos com origem em pronto-socorro (97%, contra 56% na base) e tipo de admissão de emergência (88%, contra 53%).
- **Perfil B:** maior presença de atendimentos provenientes de encaminhamento médico (76%, contra 29%) e de admissões eletivas (49%, contra 19%). Também apresenta maior mediana de procedimentos em relação à base.
- **Perfil C:** maior presença de atendimentos com origem não informada (82%, contra 7%). Apresenta também diferenças na distribuição das categorias de resultado máximo de glicemia.

Essas características descrevem diferenças observadas na composição dos grupos. Não demonstram, por si só, diferenças de gravidade clínica, qualidade assistencial ou risco individual.

### Reinternação histórica

A aplicação apresenta a distribuição histórica de reinternação de cada perfil, sempre acompanhada da distribuição da base inteira.

| Situação de reinternação | Perfil A | Perfil B | Perfil C | Base inteira |
|:---|---:|---:|---:|---:|
| Não reinternou (`NO`) | 49,8% | 57,9% | 50,9% | 52,9% |
| Reinternação após 30 dias (`>30`) | 38,3% | 31,4% | 38,2% | 35,7% |
| Reinternação em até 30 dias (`<30`) | 11,9% | 10,7% | 10,9% | 11,4% |

!!! note "Frequência histórica, não previsão individual"

    Os percentuais representam a distribuição histórica de reinternação entre os atendimentos que compõem cada perfil. **Não correspondem à probabilidade de reinternação de um paciente específico.**

    A variável de reinternação é utilizada para caracterizar os grupos depois da atribuição, e não para formar os agrupamentos.

## Validação das entradas

A função de classificação incorpora verificações para evitar que entradas incompatíveis sejam processadas silenciosamente.

São verificadas:

- **Colunas desconhecidas:** atributos que não fazem parte das variáveis utilizadas pelo modelo são rejeitados.
- **Categorias inválidas:** valores categóricos precisam pertencer às categorias conhecidas durante a preparação dos dados.
- **Valores numéricos:** as entradas precisam respeitar o formato inteiro esperado e os limites observados na base.
- **Variáveis binárias:** precisam assumir os valores 0 ou 1.
- **Coerência entre atributos:** combinações incompatíveis com as regras estabelecidas para os dados são rejeitadas.

O notebook demonstra três situações de erro: categoria inexistente, valor numérico fora da faixa observada e combinação incoerente entre uso de insulina e quantidade de medicamentos para diabetes. Nos três testes, a entrada é barrada com uma mensagem explicativa.

A validação reduz o risco de processar entradas inválidas, mas as regras implementadas não substituem a validação clínica de um formulário real. A aplicação deverá explicitar quais informações são obrigatórias, quais podem ser omitidas e quais combinações precisam ser conferidas.

## A aplicação Streamlit

O notebook organiza as funções que poderão ser integradas à interface Streamlit:

| Função ou componente | Responsabilidade |
|:---|:---|
| `validar()` | Verifica a existência das colunas, categorias, formatos e faixas numéricas. |
| `validar_coerencia()` | Verifica combinações entre atributos relacionados. |
| `mais_parecido()` | Localiza um atendimento da base para completar os atributos não informados. |
| `classificar()` | Completa a entrada, aplica o pré-processador e atribui o perfil pelo modelo. |
| `mostrar()` | Apresenta o perfil, suas características, os indicadores de utilização e a distribuição histórica de reinternação. |

As funções de validação, busca de atendimento semelhante e classificação poderão ser transferidas para `src/deployment/`, enquanto a interface ficará responsável pela entrada dos dados e pela apresentação dos resultados.

O notebook também gera tabelas de referência para apoiar a construção da tela:

- `implantacao-perfis.csv`: resumo dos perfis e da base inteira;
- `implantacao-tracos-perfis.csv`: características predominantes de cada perfil;
- `implantacao-exemplos.csv`: resultados dos atendimentos ilustrativos.

**A interface Streamlit não está demonstrada no notebook apresentado.** Assim, sua implementação, integração e execução deverão ser verificadas separadamente antes de considerar a aplicação concluída.

### Artefatos utilizados

| Arquivo | Origem | Papel |
|:---|:---:|:---|
| `models/selecionado.json` | 04.0 | Identifica o modelo selecionado, seus parâmetros e os nomes dos perfis. |
| Arquivo `.joblib` indicado em `selecionado.json` | 04.0 | Contém o modelo de agrupamento ajustado. |
| `models/preprocessador.joblib` | 03 | Contém o pré-processador utilizado na modelagem. |
| `models/atributos_modelo.json` | 03 | Registra as colunas de entrada, os tipos de variáveis, as categorias e os limites numéricos. |
| `data/processed/diabetes_atendimentos_tratado.csv` | 02 | Base tratada em unidades de interpretação direta. |
| `data/processed/perfis.csv` | 04.0 | Registra o perfil atribuído a cada atendimento da base tratada. |
| `data/processed/diabetes_atendimentos_preprocessed.csv` | 03 | Matriz utilizada para conferir a reprodução do pré-processamento. |
| `reports/05-avaliacao.json` | 05 | Registra a avaliação dos resultados e a decisão sobre a próxima etapa. |

Os arquivos gerados pelo notebook 06 são armazenados em `docs/tabelas/`.

### Arquitetura do fluxo de classificação

| Etapa | O que acontece | Implementação | Tratamento de falha |
|:---|:---|:---|:---|
| **1 · Carga** | Carrega o modelo, o pré-processador e os arquivos de referência. | `joblib`, `json` e `pandas` | A execução não deve prosseguir se os artefatos necessários não estiverem disponíveis. |
| **2 · Validação** | Confere colunas, categorias, formatos e limites. | `validar()` | Rejeita a entrada com mensagem explicativa. |
| **3 · Preenchimento** | Recupera os atributos não informados a partir do atendimento mais parecido. | `mais_parecido()` | Rejeita a entrada quando não há candidato compatível com as categorias informadas. |
| **4 · Coerência** | Confere regras entre atributos relacionados. | `validar_coerencia()` | Rejeita combinações incompatíveis. |
| **5 · Transformação** | Aplica o mesmo pré-processador utilizado na modelagem. | `preprocessador.transform()` | A consistência do pré-processamento é verificada na carga dos artefatos. |
| **6 · Classificação** | Atribui o perfil ao atendimento. | `modelo.predict()` | A execução depende de um modelo que disponibilize `predict`. |
| **7 · Apresentação** | Exibe o perfil, suas características e a distribuição histórica de reinternação. | `mostrar()` | Os valores completados são identificados como tais. |

Um cuidado adicional diz respeito ao momento em que as informações estão disponíveis: a variável `destino_alta` é conhecida somente ao final do atendimento. Portanto, a classificação com o conjunto de atributos utilizado pelo modelo pressupõe um **atendimento concluído**, não devendo ser interpretada como ferramenta de triagem na admissão hospitalar.

## Implantação e monitoramento

A avaliação do notebook 05 não autorizou a implantação operacional do modelo. A decisão registrada foi **iterar mais**, em razão das limitações identificadas na diferenciação dos perfis quanto à utilização dos serviços, à reinternação e à separação entre os grupos.

Dessa forma, a implantação deve ser tratada como uma possibilidade futura, condicionada à revisão da preparação dos dados, da modelagem e da avaliação dos resultados.

### Etapas propostas

| Etapa | Escopo | Condição para avançar |
|:---|:---|:---|
| **1 · Protótipo acadêmico** | Organizar as funções do notebook 06 e desenvolver a interface Streamlit para demonstrar a classificação e a apresentação dos perfis. | Integração correta dos artefatos, validações de entrada e apresentação explícita das limitações do modelo. |
| **2 · Nova iteração do modelo** | Revisar as decisões de preparação e testar alternativas de agrupamento, com nova avaliação dos critérios de sucesso. | Evidências de melhoria na diferenciação dos perfis e atendimento aos critérios de sucesso estabelecidos para a nova avaliação. |
| **3 · Avaliação de viabilidade operacional** | Examinar a possibilidade de aplicação em contexto hospitalar, incluindo adequação dos dados, validação com profissionais e requisitos de governança. | Validação em contexto real, avaliação de segurança e utilidade, definição de responsáveis e autorização institucional. |

As etapas são uma proposta de continuidade do projeto, não um cronograma de implantação já aprovado. O desenvolvimento do protótipo pode ocorrer em paralelo à revisão do modelo, desde que os resultados sejam identificados como experimentais.

### Monitoramento

Como se trata de aprendizado não supervisionado, não há um rótulo de referência que permita acompanhar diretamente a acurácia da classificação. O monitoramento deverá observar a estabilidade da estrutura dos grupos, a composição dos atendimentos e a qualidade das entradas.

Os indicadores abaixo são propostas para uma eventual aplicação futura. Seus valores de referência e gatilhos ainda precisam ser definidos a partir de uma linha de base e de requisitos institucionais.

| Indicador | O que acompanha | Periodicidade proposta |
|:---|:---|:---|
| Distribuição dos atributos de entrada | Mudanças nas características dos atendimentos em relação à base utilizada na modelagem. | Mensal |
| Participação dos perfis | Mudanças na proporção de atendimentos atribuídos a cada grupo. | Mensal |
| Integridade das entradas | Frequência de campos ausentes, valores inválidos e combinações rejeitadas. | A cada execução ou carga |
| Taxa de preenchimento | Proporção de atributos completados por meio de atendimentos semelhantes. | Mensal |
| Estabilidade dos agrupamentos | Mudanças na estrutura dos grupos e na silhueta em novas avaliações. | A cada nova versão do modelo |
| Distribuição histórica de reinternação | Mudanças nas frequências observadas de reinternação por perfil. | Periódica, conforme disponibilidade dos resultados |

A distribuição histórica de reinternação deve ser interpretada com cautela: uma alteração nos percentuais pode decorrer de mudanças na composição dos atendimentos, nas práticas assistenciais ou nas características da população, não necessariamente de uma mudança na qualidade do agrupamento.

### Reciclagem do modelo

Uma eventual atualização do modelo deverá ser conduzida como uma nova iteração da metodologia CRISP-DM, com revisão da preparação dos dados, comparação entre algoritmos, avaliação da estabilidade e verificação dos critérios de sucesso.

O índice de Rand ajustado (ARI) poderá ser utilizado para comparar a partição vigente com uma nova partição, desde que ambas sejam calculadas sobre os mesmos atendimentos. A decisão de substituir o modelo não deverá depender exclusivamente desse índice: será necessário examinar também a interpretação dos perfis e sua utilidade no contexto de aplicação.

Não foi estabelecida, neste momento, uma periodicidade definitiva para o retreinamento. Essa decisão dependerá da disponibilidade de novos dados, da estabilidade observada e da viabilidade de realizar uma nova validação.

## Entregas e situação atual

| Entrega | Finalidade | Situação |
|:---|:---|:---|
| Modelo BIRCH selecionado | Atribuição de perfis aos atendimentos. | Disponível como artefato experimental. |
| Pré-processador e atributos do modelo | Transformação e validação de novas entradas. | Disponíveis. |
| Base tratada com perfis atribuídos | Consulta e caracterização dos grupos. | Disponível. |
| Tabelas de caracterização dos perfis | Apresentação dos valores típicos e características predominantes. | Geradas pelo notebook 06. |
| Exemplos de classificação | Demonstração do fluxo com entradas ilustrativas. | Executados no notebook 06. |
| Funções para classificação | Integração futura com uma interface. | Demonstradas no notebook; integração em módulo próprio pendente de verificação. |
| Aplicação Streamlit | Interface para entrada e consulta dos resultados. | Em desenvolvimento; não demonstrada no notebook enviado. |
| Nova versão do modelo | Revisão dos perfis e atendimento aos critérios de sucesso. | Pendente de nova iteração. |
| Validação em contexto hospitalar | Avaliação da utilidade e segurança em ambiente real. | Não realizada. |

## Limitações para a implantação

Algumas limitações precisam acompanhar qualquer apresentação ou utilização dos resultados:

- **Validação dos perfis:** o modelo não atendeu a todos os critérios de sucesso do notebook 05, e a silhueta de 0,127 indica baixa separação entre os grupos.
- **Utilidade assistencial:** as diferenças observadas não demonstraram diferenciação suficiente nas medidas de utilização ou na reinternação.
- **Preenchimento de dados:** os atributos ausentes são recuperados de outro atendimento, podendo produzir uma representação parcialmente diferente do caso real.
- **Momento da classificação:** a presença de `destino_alta` entre os atributos restringe a aplicação a atendimentos concluídos.
- **Representatividade:** a base é histórica, reúne atendimentos de hospitais dos Estados Unidos entre 1999 e 2008 e não representa automaticamente a realidade atual dos hospitais brasileiros.
- **Validação externa:** não há parceria hospitalar ou avaliação com dados de uma instituição brasileira.
- **Uso clínico:** os perfis são agrupamentos exploratórios e não constituem diagnósticos, estratificação clínica validada ou previsão individual de reinternação.

Assim, a fase 6 demonstra a possibilidade técnica de integrar os artefatos de modelagem a um fluxo de classificação de novos atendimentos. A transformação desse protótipo em uma ferramenta operacional depende, entretanto, da melhoria e validação dos perfis, da implementação efetiva da interface e de uma avaliação específica de adequação ao contexto hospitalar.