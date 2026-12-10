# Preparação dos dados

CRISP-DM — fase 3. Transformar a base original em duas representações complementares: uma base tratada, com os dados organizados em variáveis interpretáveis e unidades próximas do contexto hospitalar, e uma base pré-processada, preparada para os algoritmos de agrupamento baseados em distância.

Os problemas de qualidade e as características da fonte foram examinados no entendimento dos dados. Nesta fase, os notebooks 02 e 03 registram as decisões de tratamento, construção de atributos, codificação e transformação. Cada ajuste realizado na base tratada é documentado com seu motivo, evidência e quantidade de registros afetados.

A unidade de análise é o atendimento hospitalar: cada linha representa uma internação, e um mesmo paciente pode aparecer em mais de um registro. A variável de reinternação é mantida para caracterizar os grupos posteriormente, mas não participa da formação dos agrupamentos.

## Arquitetura em camadas

```mermaid
flowchart TD
    A["UCI Machine Learning Repository<br/>diabetic_data.csv<br/>101.766 × 50"] -->|"notebook 02 · ajustes"| B
    B["data/processed/diabetes_atendimentos_tratado.csv<br/>99.340 × 26 · unidades interpretáveis"] -->|"notebook 03 · pré-processamento"| C
    C["data/processed/diabetes_atendimentos_preprocessed.csv<br/>99.340 × 51 · matriz numérica"]
    D["models/preprocessador.joblib<br/>pré-processador ajustado"] -.->|"transforma novos atendimentos"| C
    E["models/atributos_modelo.json<br/>atributos, categorias e limites"] -.->|"orienta validação"| C
```

| Camada | Arquivo | Papel |
|:---|:---|:---|
| **Original** | `data/raw/diabetic_data.csv` | Dados de origem, preservados como referência para o reprocessamento |
| **Tratada** | `data/processed/diabetes_atendimentos_tratado.csv` | Registros com ausências padronizadas, categorias agrupadas e atributos derivados, em representação interpretável |
| **Pré-processada** | `data/processed/diabetes_atendimentos_preprocessed.csv` | Matriz numérica com variáveis transformadas e codificadas para a modelagem |
| **Artefato** | `models/preprocessador.joblib` | Pré-processador ajustado, reutilizável na transformação de novos atendimentos |
| **Configuração** | `models/atributos_modelo.json` | Descrição dos atributos de entrada, categorias válidas, transformações e limites numéricos |

A base original é mantida como referência. Os ajustes são realizados sobre uma leitura dessa fonte, e os resultados são salvos em arquivos separados na pasta data/processed/. Assim, a base de origem não precisa ser modificada para que o fluxo seja reexecutado.

Não há uma camada intermediária de seleção de colunas: a definição dos atributos que entram na modelagem é realizada no notebook 03, a partir dos papéis registrados no dicionário da base tratada.

## A curadoria, regra a regra

A curadoria, regra a regra

O notebook 02 aplica os ajustes em sequência. A documentação de auditoria é armazenada em docs/tabelas/ajustes-dados.csv, com 27 registros que identificam o ajuste, sua justificativa, a evidência utilizada e a quantidade de registros afetados.

| # | Ajuste | Evidência / registros afetados | Motivo |
|---:|:---|:---|:---|
| **1** | Converter `?` em valores ausentes | Sete variáveis; destaque para peso, com 98.569 ausências | Padronizar a representação de dados ausentes para permitir sua análise e tratamento |
| **2** | Converter `Unknown/Invalid` em ausente em sexo | 3 registros | Evitar tratar uma categoria inválida como uma categoria substantiva |
| **3** | Remover peso | 96,86% de ausência | A proporção de ausências inviabiliza uma imputação confiável |
| **4** | Remover `especialidade_medica` | 49,08% de ausência e 73 categorias | Combinação de ausência elevada e cardinalidade alta |
| **5** | Remover `codigo_fonte_pagadora` | 39,56% de ausência | Informação de pagamento, sem contribuição direta suficientemente justificada para a segmentação proposta |
| **6** | Remover `examida` e `citogliptona` | 100% dos registros na categoria `No` em cada variável | Variáveis constantes, sem capacidade de distinguir os atendimentos |
| **7** | Remover atendimentos com destino de alta associado a óbito ou *hospice* | 2.423 atendimentos, envolvendo 2.399 pacientes | Evitar que a impossibilidade de uma reinternação posterior influencie a caracterização dos grupos |
| **8** | Remover registros com sexo ausente | 3 atendimentos | Quantidade muito pequena de casos, sem informação para a caracterização demográfica |
| **9** | Agrupar códigos de tipo de admissão | 8 códigos originais em categorias interpretáveis | Substituir códigos numéricos por categorias com significado para a análise |
| **10** | Agrupar códigos de origem da admissão | 17 códigos originais em categorias interpretáveis | Reduzir a complexidade e facilitar a interpretação |
| **11** | Agrupar códigos de destino da alta | 26 códigos originais em categorias interpretáveis | Organizar os destinos em categorias mais compreensíveis |
| **12** | Tratar códigos relacionados a nascimento como `Não informado` | 14 registros identificados | Evitar atribuir significado inadequado a códigos cuja ocorrência é inconsistente com a faixa etária da maioria dos registros |
| **13** | Agrupar diagnósticos CID-9 | Centenas de códigos reduzidos a 9 grupos clínicos gerais | Reduzir a cardinalidade e preservar informação sobre o domínio diagnóstico |
| **14** | Tratar ausência nos resultados de exames como `Sem exame` | 94.188 registros em glicemia e 82.506 em hemoglobina glicada | Distinguir atendimentos sem resultado registrado daqueles com resultado disponível |
| **15** | Construir indicadores de medicamentos | Quantidade de medicamentos, uso de insulina e metformina e alteração de medicação | Resumir informações de tratamento em atributos mais manejáveis |
| **16** | Construir atributos derivados dos diagnósticos | Grupo do diagnóstico principal e quantidade de grupos diagnósticos | Representar o perfil diagnóstico sem manter a cardinalidade original dos códigos |
| **17** | Retirar `uso_medicacao_diabetes` da lista de atributos do modelo | Redundância integral com a quantidade de medicamentos para diabetes | Evitar incluir uma variável que reproduz informação já representada por outro atributo |
| **18** | Agrupar categorias raras de admissão | Centro de trauma: 18 atendimentos | Reduzir categorias com frequência muito baixa |
| **19** | Agrupar categorias raras de origem da admissão | HMO e ordem judicial ou policial: 200 atendimentos somados | Reduzir categorias com frequência muito baixa |

As linhas acima sintetizam as principais operações realizadas. O registro de auditoria contém 27 entradas, pois algumas operações são documentadas separadamente por variável ou etapa. Os números de registros afetados não devem ser somados para calcular o total de atendimentos alterados: um mesmo registro pode ser alcançado por mais de uma regra.

O resultado é a base tratada: 99.340 atendimentos × 26 colunas, sem valores ausentes nas variáveis verificadas para uso, caracterização e identificação.

## Atenção à população analisada

A exclusão dos atendimentos com destino de alta associado a óbito ou hospice modifica a população estudada. Os agrupamentos representam, portanto, os atendimentos elegíveis que permaneceram após esse filtro, e não todos os registros originais da base. A decisão também não significa que todos os demais atendimentos sejam comparáveis em suas condições clínicas ou possibilidades de reinternação.

## Os atributos construídos

Além da padronização e do agrupamento de categorias, o notebook 02 constrói variáveis que resumem informações originalmente distribuídas em várias colunas.

| Atributo | Como é construído | Finalidade |
|:---|:---|:---|
| `qtd_medicamentos_diabetes` | Conta quantos dos 21 medicamentos apresentam estado diferente de `No` | Representar a quantidade de medicamentos para diabetes utilizados no atendimento |
| `usou_insulina` | Indicador de uso de insulina | Identificar a presença desse tratamento |
| `usou_metformina` | Indicador de uso de metformina | Identificar a presença desse tratamento |
| `alterou_medicacao` | Indicador derivado da variável de alteração da medicação | Representar se houve alteração no tratamento medicamentoso |
| `grupo_diagnostico_principal` | Grupo CID-9 correspondente ao diagnóstico principal | Representar o domínio geral do diagnóstico principal |
| `qtd_grupos_diagnostico` | Conta os grupos distintos presentes nos três campos de diagnóstico | Resumir a diversidade dos grupos diagnósticos registrados |
| `reinternacao_30d` | Indicador de reinternação em menos de 30 dias | Permitir caracterização posterior dos agrupamentos |

A variável uso_medicacao_diabetes não é utilizada como atributo do modelo porque reproduz a informação de qtd_medicamentos_diabetes: quando não há medicamento contado, o uso é No; quando há um ou mais, o uso é Yes.

As variáveis situacao_reinternacao e reinternacao_30d são mantidas para a caracterização dos grupos, não para a formação dos agrupamentos. Os identificadores id_atendimento e id_paciente também permanecem na base tratada, mas não são atributos de entrada do modelo. O identificador do paciente será útil em análises posteriores para verificar se os agrupamentos estão reunindo atendimentos repetidos dos mesmos indivíduos.

## O pré-processamento

O notebook 03 prepara os 22 atributos definidos como entrada para a modelagem. O tratamento depende do tipo de variável registrado no dicionário e das características observadas na distribuição dos dados.

| Bloco | Variáveis de entrada | Transformação | Finalidade |
|:---|---:|:---|:---|
| **Numéricas assimétricas** | 6 | `log1p` seguido de `MinMaxScaler` | Reduzir a compressão provocada por distribuições muito assimétricas antes da normalização |
| **Demais numéricas** | 4 | `MinMaxScaler` | Colocar as variáveis em uma escala de 0 a 1 |
| **Binárias** | 3 | Mantidas como `0` e `1` | Preservar a representação binária original |
| **Ordinais** | 3 | `OrdinalEncoder` seguido de `MinMaxScaler` | Representar as categorias segundo a ordem definida no arquivo de escalas |
| **Nominais** | 6 | `OneHotEncoder` | Converter categorias sem ordem natural em indicadores binários |

As seis variáveis que recebem log1p são qtd_atendimentos_emergenciais, qtd_atendimentos_ambulatoriais, qtd_internacoes_anteriores, qtd_medicamentos, qtd_procedimentos e dias_internacao. A transformação foi definida a partir do critério de assimetria superior a 1, observado no conjunto de treinamento.

As variáveis numéricas são normalizadas com MinMaxScaler, que ajusta seus valores à amplitude de 0 a 1. As binárias permanecem como indicadores 0/1. As ordinais são codificadas conforme as sequências definidas em escala.csv, enquanto as nominais são convertidas em indicadores pelo OneHotEncoder.

A transformação gera uma matriz com 51 features, a partir dos 22 atributos originais:

| Tipo de feature | Quantidade de features |
|:---|---:|
| **Numéricas com `log1p`** | 6 |
| **Demais numéricas** | 4 |
| **Binárias** | 3 |
| **Ordinais** | 3 |
| **Nominais codificadas em *one-hot*** | 35 |
| **Total** | **51** |

A matriz resultante possui 99.340 linhas × 51 colunas. As 35 features nominais correspondem às categorias das seis variáveis nominais, e não a 35 variáveis originais independentes.

## Por que transformações diferentes?

As variáveis não têm todas a mesma natureza. Aplicar uma única transformação indistintamente poderia produzir representações inadequadas: códigos nominais, por exemplo, não devem ser tratados como se fossem medidas numéricas ordenadas; já as contagens de utilização hospitalar podem apresentar distribuições bastante assimétricas.

O pré-processador utiliza, portanto, transformações específicas para cada família de atributos. A finalidade é tornar as variáveis comparáveis na representação numérica utilizada pelos algoritmos de distância, preservando, tanto quanto possível, a informação contida nos dados.

Há, entretanto, decisões que precisam ser consideradas na interpretação dos resultados. A codificação ordinal pressupõe uma ordem entre as categorias e, após a normalização, intervalos numéricos iguais entre níveis consecutivos. Essa suposição merece atenção principalmente nos resultados de exames.

Em particular, Sem exame é uma condição de ausência de medição, e não necessariamente um nível clínico inferior a Norm, >7, >8, >200 ou >300. Sua inclusão como primeiro nível ordinal é uma decisão de representação que deverá ser avaliada quanto ao efeito sobre as distâncias e a interpretação dos agrupamentos.

## O efeito da codificação nominal

O efeito da codificação nominal

O uso de OneHotEncoder gera 35 colunas para representar as categorias das seis variáveis nominais. Isso não significa, por si só, que as variáveis nominais tenham peso maior apenas por ocuparem mais colunas.

Em uma distância euclidiana, duas categorias diferentes de uma mesma variável one-hot produzem uma contribuição de distância de (\sqrt{2}), independentemente do número total de categorias daquela variável. A influência efetiva das variáveis nominais depende de quantas delas diferem entre dois atendimentos e de como essas diferenças se combinam com as contribuições das variáveis numéricas e ordinais.

Por isso, a quantidade de colunas não é suficiente para concluir que um bloco domina a distância. A contribuição dos diferentes tipos de atributos deve ser examinada na avaliação da modelagem.

## O que esta fase deixou em aberto

A preparação produz uma matriz consistente e um pré-processador reutilizável, mas algumas decisões ainda precisam ser acompanhadas durante a modelagem e a avaliação.

### O que esta fase deixou em aberto

A preparação produz uma matriz consistente e um pré-processador reutilizável, mas algumas decisões ainda precisam ser acompanhadas durante a modelagem e a avaliação.

| Questão | Possível efeito | Encaminhamento |
|:---|:---|:---|
| `Sem exame` é codificado como menor nível ordinal | A ausência de medição pode ser interpretada como posição inferior em uma escala clínica | Avaliar alternativas de representação e o efeito dessa decisão sobre os agrupamentos |
| A codificação ordinal utiliza intervalos numéricos iguais | A distância entre níveis pode não corresponder à diferença substantiva entre categorias | Interpretar os resultados considerando essa hipótese de codificação |
| Variáveis relacionadas a medicamentos permanecem no conjunto | A combinação de atributos correlacionados pode ampliar sua influência na distância | Examinar a contribuição desses atributos na caracterização dos grupos |
| Categorias nominais desconhecidas podem aparecer em novos atendimentos | O `OneHotEncoder` configurado com `handle_unknown='ignore'` não gera erro para categorias nominais inéditas | Validar os valores de entrada com as categorias registradas em `atributos_modelo.json` |
| Valores numéricos fora dos limites observados no treinamento podem ser informados | A transformação `MinMax` pode produzir valores fora da faixa esperada de 0 a 1 | Utilizar os limites registrados no arquivo de configuração na validação dos dados de entrada |
| Avisos do ambiente são suprimidos globalmente no notebook | Alertas relevantes das bibliotecas podem deixar de ser exibidos | Rever a supressão indiscriminada de *warnings* |

Essas questões não invalidam automaticamente a matriz produzida, mas delimitam as hipóteses e os cuidados necessários para interpretar os agrupamentos.

## Reprodutibilidade e uso na aplicação

Ao final do notebook 03, a matriz pré-processada é salva em data/processed/diabetes_atendimentos_preprocessed.csv, e o pré-processador ajustado é persistido em models/preprocessador.joblib. O arquivo models/atributos_modelo.json registra as colunas de entrada, categorias válidas, transformações e limites numéricos utilizados.

O notebook também recarrega o pré-processador salvo e compara a transformação resultante com a matriz gerada originalmente. A verificação confirma que o artefato persistido reproduz o mesmo pré-processamento no conjunto utilizado.

Por fim, um atendimento de exemplo é submetido ao pré-processador. O registro, com os 22 atributos esperados, é convertido em um vetor de 51 features, mantendo a mesma estrutura da matriz de treinamento. O notebook também testa a rejeição de uma categoria ordinal desconhecida.

Esses testes demonstram que a transformação de novos registros pode reutilizar o pré-processador ajustado. Ainda não demonstram a atribuição de um atendimento a um agrupamento, pois essa etapa depende do modelo de clustering, desenvolvido posteriormente.

Como destino_alta é conhecido ao final da internação, a utilização prevista é para atendimentos concluídos. A aplicação deverá validar os valores recebidos antes da transformação e, depois de treinado o modelo, utilizar o mesmo pré-processador e o mesmo espaço de features da modelagem.