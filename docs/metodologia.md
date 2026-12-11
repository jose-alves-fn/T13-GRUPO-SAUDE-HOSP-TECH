# Metodologia

O projeto adota a metodologia CRISP-DM (Cross-Industry Standard Process for Data Mining) como referência para organizar o ciclo de vida do trabalho, desde a compreensão do problema e dos dados até a avaliação dos resultados e o planejamento de uma possível implantação.

A metodologia orienta as atividades de forma iterativa, permitindo que descobertas realizadas em uma fase levem à revisão de decisões anteriores. Essa característica é especialmente importante em projetos de aprendizado não supervisionado, nos quais a qualidade e a utilidade dos agrupamentos precisam ser investigadas e confrontadas com os objetivos do negócio.

## CRISP-DM

A CRISP-DM é uma metodologia de referência para projetos de mineração de dados, desenvolvida para organizar as atividades envolvidas na transformação de dados em conhecimento útil. Sua estrutura pode ser aplicada a diferentes problemas de ciência de dados, incluindo análise exploratória, aprendizado de máquina e descoberta de padrões.

A metodologia é composta por seis fases que ajudam a planejar, organizar e executar o projeto:

- Entendimento do negócio: quais necessidades precisam ser atendidas?
- Entendimento dos dados: quais dados estão disponíveis e o que eles permitem investigar?
- Preparação dos dados: como organizar e transformar os dados para a modelagem?
- Modelagem: quais técnicas podem ser aplicadas e como comparar seus resultados?
- Avaliação: os resultados atendem aos objetivos e critérios de sucesso?
- Implantação: como disponibilizar os resultados para utilização pelas partes interessadas?
- Uma visão geral da CRISP-DM é apresentada na figura abaixo.

As fases não representam necessariamente uma sequência linear. Durante o desenvolvimento, resultados e dificuldades identificados em uma etapa podem exigir o retorno a fases anteriores, com revisão de decisões e procedimentos.

Uma visão geral da CRISP-DM é apresentada na Figura abaixo.

![](imagens/flow_crispdm.png)

#### ENTENDIMENTO DE NEGÓCIO 

A fase de entendimento do negócio busca compreender o problema, os objetivos e os requisitos do projeto. É necessário estabelecer o que se pretende alcançar, quais resultados serão considerados úteis e quais restrições precisam ser observadas.

Essa fase pode ser organizada em quatro tarefas:

- Determinar os objetivos do negócio: compreender a necessidade que motiva o projeto e definir os resultados esperados. Neste trabalho, o objetivo é investigar se a segmentação de atendimentos hospitalares de pacientes com diabetes pode identificar perfis úteis para caracterizar diferenças nos padrões de utilização dos serviços e de reinternação.
- Avaliar a situação: identificar os recursos disponíveis, as características dos dados, as restrições, os riscos e as condições necessárias para executar o projeto.
- Determinar as metas de mineração de dados: traduzir os objetivos do negócio em metas técnicas. Neste projeto, a principal meta é identificar agrupamentos de atendimentos com características semelhantes, utilizando técnicas de aprendizado não supervisionado, e avaliar sua coerência, estabilidade e utilidade.
- Produzir o plano do projeto: definir as atividades, os métodos, as ferramentas, os produtos esperados e a organização das etapas de desenvolvimento.

O entendimento do negócio é fundamental para evitar que a escolha de algoritmos e métricas se torne um objetivo em si. Um agrupamento matematicamente possível não é necessariamente útil para responder ao problema que motivou o projeto.

#### ENTENDIMENTO DOS DADOS 

A fase de entendimento dos dados direciona o trabalho para a identificação, a coleta e a análise dos conjuntos de dados disponíveis. O objetivo é compreender suas características, avaliar sua qualidade e verificar em que medida permitem responder às questões do projeto.

Essa fase compreende quatro tarefas:

- Coletar os dados iniciais: obter os dados necessários e disponibilizá-los no ambiente de análise. Neste projeto, a fonte utilizada é a base pública Diabetes 130-US Hospitals, disponibilizada pelo UCI Machine Learning Repository.
- Descrever os dados: examinar e documentar suas propriedades, como formato, quantidade de registros, número de variáveis, tipos de dados e unidade de análise.
- Explorar os dados: realizar análises estatísticas e visuais para investigar distribuições, padrões, relações entre variáveis e características relevantes para o problema.
- Verificar a qualidade dos dados: identificar valores ausentes, inconsistências, categorias pouco frequentes, valores extremos e outras limitações que possam comprometer as análises posteriores.

Neste projeto, a unidade de análise é o atendimento hospitalar. Assim, cada registro representa um atendimento, e um mesmo paciente pode aparecer em mais de um registro. Essa distinção orienta tanto a preparação dos dados quanto a interpretação dos agrupamentos.


#### PREPARAÇÃO DOS DADOS 

A preparação dos dados reúne as atividades necessárias para construir o conjunto que será utilizado na modelagem. É uma fase particularmente importante porque as escolhas de limpeza, seleção, codificação e transformação influenciam diretamente os resultados dos algoritmos.

Ela pode ser organizada em cinco tarefas:

- Selecionar os dados: definir quais registros e variáveis serão utilizados, documentando os motivos para inclusão ou exclusão.
- Limpar os dados: tratar valores ausentes, inconsistências, categorias inadequadas e registros que não atendam aos critérios definidos para a análise.
- Construir dados: criar novos atributos a partir das variáveis disponíveis, de modo a representar características relevantes para o problema.
- Integrar dados: combinar diferentes fontes ou conjuntos de dados, quando necessário.
- Formatar os dados: realizar as transformações necessárias para adequar os atributos às exigências dos algoritmos, incluindo codificação de variáveis categóricas e escalonamento de variáveis numéricas.

Neste trabalho, a preparação inclui a padronização de valores ausentes, a exclusão de registros de atendimentos com determinados destinos de alta, o agrupamento de categorias, a construção de atributos derivados e a transformação dos dados para uma matriz adequada aos algoritmos de agrupamento.

Também é realizada a separação entre atributos utilizados na formação dos grupos e variáveis reservadas à caracterização posterior. A situação de reinternação, por exemplo, não participa da formação dos agrupamentos: é utilizada posteriormente para investigar como essa característica se distribui entre os perfis identificados.

#### MODELAGEM 

Na fase de modelagem são selecionadas, configuradas e executadas as técnicas de mineração de dados. Diferentes algoritmos e parâmetros podem ser experimentados, e seus resultados são comparados segundo critérios compatíveis com o problema.

Essa fase compreende quatro tarefas:

- Selecionar as técnicas de modelagem: escolher os algoritmos adequados aos objetivos do projeto. Neste trabalho, são investigadas técnicas de agrupamento (clustering), incluindo métodos particionais, hierárquicos, probabilísticos e baseados em densidade.
- Gerar o desenho do experimento: definir como os algoritmos serão comparados, quais parâmetros serão testados, quais amostras serão utilizadas e quais métricas serão consideradas.
- Construir os modelos: executar os algoritmos com as configurações definidas, gerar os agrupamentos e registrar seus resultados.
- Avaliar os modelos: comparar as soluções obtidas considerando a separação entre grupos, a distribuição dos atendimentos, a possibilidade de atribuir novos registros e a interpretabilidade dos perfis.

Diferentemente de problemas supervisionados de classificação e regressão, a segmentação não dispõe de rótulos previamente conhecidos que permitam avaliar os resultados por uma taxa convencional de acerto. Por isso, a análise considera medidas internas de agrupamento, como a silhueta, e critérios complementares de distribuição, estabilidade e utilidade para o problema.

Neste projeto, também são utilizadas técnicas de redução de dimensionalidade, como PCA e UMAP, para investigar a estrutura dos dados, e regras de associação para identificar padrões recorrentes entre características dos atendimentos. Essas análises complementam a investigação, mas não substituem a avaliação dos agrupamentos.

A experimentação pode exigir revisões sucessivas de algoritmos, parâmetros e representações dos dados. A escolha de uma solução não deve depender exclusivamente de uma única métrica: é necessário considerar se os grupos identificados apresentam diferenças relevantes e se podem ser interpretados de maneira coerente com os objetivos do projeto.


#### AVALIAÇÃO

A fase de avaliação analisa os resultados de forma mais ampla, verificando se a solução encontrada atende aos objetivos do negócio e se existem condições para avançar para uma possível implantação.

Enquanto a avaliação realizada durante a modelagem compara tecnicamente os algoritmos e suas configurações, esta fase considera também a utilidade dos resultados, as limitações encontradas e a necessidade de revisar o trabalho.

Essa fase compreende três tarefas:

- Avaliar os resultados: verificar se os agrupamentos atendem aos critérios de sucesso definidos, considerando sua distribuição, separação, estabilidade, interpretabilidade e diferenças entre os perfis.
- Revisar o processo: examinar as atividades realizadas, identificar limitações, verificar decisões metodológicas e registrar questões que precisam ser corrigidas ou investigadas.
- Determinar as próximas etapas: decidir se os resultados permitem avançar para a implantação, se é necessário realizar novas iterações ou se o problema deve ser reformulado.

Neste projeto, a avaliação considera especialmente se os perfis identificados apresentam diferenças relevantes nos padrões de utilização hospitalar e na distribuição da reinternação. A existência de diferenças estatisticamente significativas, isoladamente, não é suficiente: também é necessário avaliar a magnitude dos efeitos e sua relevância prática.

A decisão de avançar depende, portanto, da convergência entre os resultados técnicos e os objetivos do negócio. Uma solução que não atenda aos critérios estabelecidos pode exigir ajustes na representação dos dados, nos atributos utilizados ou nas técnicas de agrupamento.

#### IMPLANTAÇÃO 

A fase de implantação trata da disponibilização dos resultados para utilização pelas partes interessadas. A complexidade dessa etapa depende da finalidade do projeto e pode envolver desde a produção de relatórios até o desenvolvimento de aplicações que utilizem os modelos treinados.

Essa fase compreende quatro tarefas:

- Planejar a implantação: definir como os resultados serão disponibilizados, quais recursos serão necessários e como ocorrerá a utilização da solução.
- Planejar o monitoramento e a manutenção: estabelecer procedimentos para acompanhar o desempenho da solução, identificar mudanças nos dados e avaliar a necessidade de atualização dos modelos.
- Produzir o relatório final: documentar o desenvolvimento, as decisões metodológicas, os resultados, as limitações e as recomendações decorrentes do trabalho.
- Revisar o projeto: realizar uma retrospectiva do processo, identificando dificuldades, aprendizados e oportunidades de melhoria.

Neste trabalho, a implantação é uma etapa planejada, ainda não concluída. A proposta é desenvolver uma aplicação que permita informar os atributos de um atendimento hospitalar concluído, aplicar o pré-processamento e o modelo de agrupamento já ajustados e apresentar o perfil mais semelhante, acompanhado de informações descritivas do grupo.

A disponibilização dessa aplicação depende da conclusão da avaliação e da implementação dos componentes necessários. Além disso, a utilização operacional de um modelo exige acompanhamento contínuo, especialmente para verificar se mudanças nas características dos atendimentos comprometem a pertinência dos perfis identificados.

## Análise Exploratória

A análise exploratória dos dados busca compreender suas características e investigar padrões, distribuições e relações entre variáveis antes da modelagem. Essa etapa auxilia na identificação de problemas de qualidade, orienta decisões de preparação e permite formular hipóteses que poderão ser investigadas nas etapas seguintes.

A análise pode ser organizada em diferentes abordagens, conforme apresentado na figura abaixo.

1. Análise estatística univariada: investiga individualmente cada variável, examinando distribuições de frequência, medidas de posição e dispersão, assimetria, curtose e valores extremos.
2. Análise bivariada: investiga relações entre pares de variáveis, permitindo identificar associações, correlações e diferenças entre grupos. Essas relações não demonstram, por si só, causalidade.
3. Análise multivariada: investiga padrões e relações envolvendo várias variáveis simultaneamente, permitindo compreender estruturas que não seriam identificadas pela análise isolada de cada característica.
4. Análise de valores ausentes: identifica a ocorrência e a distribuição de dados ausentes, mensurando sua frequência e avaliando possíveis impactos nas análises.
5. Detecção de valores discrepantes: identifica observações com valores extremos ou comportamentos distintos dos demais registros, investigando sua natureza e possível influência nas análises.
6. Análise de correlação e associação: utiliza medidas estatísticas para investigar relações entre variáveis, considerando a natureza dos dados e os pressupostos de cada medida.
7. Análise da contribuição das características e redução de dimensionalidade: investiga como as variáveis participam da estrutura dos dados e avalia representações com menor número de dimensões, preservando informações relevantes para a análise.

No projeto, essas abordagens são utilizadas em diferentes momentos do desenvolvimento. A análise exploratória inicial orienta a preparação dos dados, enquanto análises multivariadas e técnicas de redução de dimensionalidade são retomadas durante a investigação da estrutura dos agrupamentos.

## Tecnologia e Ferramentas

O desenvolvimento de projetos de ciência de dados exige uma abordagem multidisciplinar, combinando conhecimentos de matemática, estatística, programação, inteligência artificial e engenharia da computação.

As ferramentas utilizadas neste projeto apoiam o gerenciamento do ambiente, a organização do código, a análise dos dados, a modelagem e a documentação dos resultados.

O desenvolvimento de projetos de ciência de dados exige uma abordagem multidisciplinar, combinando conhecimentos de matemática, estatística, programação, inteligência artificial e engenharia da computação.

As ferramentas utilizadas neste projeto apoiam o gerenciamento do ambiente, a organização do código, a análise dos dados, a modelagem e a documentação dos resultados.

| Ferramenta | Descrição |
|:---|:---|
| **GitHub** | Hospedagem do repositório e controle de versões do código e dos artefatos do projeto. |
| **uv** | Gerenciamento do ambiente virtual e das dependências do projeto. |
| **Python** | Linguagem utilizada na preparação dos dados, análise exploratória, implementação dos algoritmos e modelagem. |
| **Jupyter Notebook** | Ambiente interativo para execução, experimentação e documentação das análises. |
| **Pandas** | Manipulação, organização e análise de dados tabulares. |
| **NumPy** | Operações numéricas e manipulação de matrizes e vetores. |
| **scikit-learn** | Pré-processamento, algoritmos de agrupamento, redução de dimensionalidade e avaliação de modelos. |
| **SciPy** | Cálculos estatísticos, distâncias e procedimentos de análise. |
| **Matplotlib e Seaborn** | Construção de gráficos e visualizações para análise dos dados e dos resultados. |
| **UMAP** | Redução não linear de dimensionalidade para investigação da estrutura dos dados. |
| **Joblib** | Persistência e recuperação de modelos e objetos de pré-processamento. |
| **MkDocs** | Organização e publicação da documentação técnica do projeto. |

### Algoritmos implementados no projeto

Além dos algoritmos disponibilizados pelas bibliotecas utilizadas, o projeto contempla implementações complementares de técnicas de agrupamento e mineração de padrões. Essas implementações permitem explorar o funcionamento dos métodos e ampliar as possibilidades de experimentação.

| Implementação | Onde | Por quê |
|:---|:---|:---|
| **K-Means Manhattan (K-Medianas)** | `notebooks/04-0` e `notebooks/04-1`; módulo de modelos customizados | Utiliza distância Manhattan e centros definidos pelas medianas, em contraste com o K-Means euclidiano tradicional. |
| **K-Medoids** | `notebooks/04-0` e `notebooks/04-1`; módulo de modelos customizados | Utiliza atendimentos reais como representantes dos grupos, em vez de centroides calculados. |
| **K-Means Mahalanobis** | `notebooks/04-0` e `notebooks/04-1` | Explora a distância de Mahalanobis por meio do branqueamento da matriz de atributos com PCA. |
| **Eclat** | `notebooks/04-3`; `src/model/associacao.py` | Implementa mineração de conjuntos frequentes com representação vertical, não disponibilizada diretamente pelo `mlxtend` nas mesmas condições dos algoritmos Apriori e FP-Growth. |
| **Dissimilaridade de Gower** | `src/model/distancias.py` | Implementa uma medida de dissimilaridade apropriada para dados mistos, mas não integra a cadeia de modelagem executada nesta primeira iteração. |

As implementações customizadas seguem interfaces que permitem sua utilização nos experimentos de modelagem. Os resultados dessas técnicas são comparados com os de algoritmos disponibilizados pelas bibliotecas, utilizando critérios compatíveis com o problema.

A investigação das técnicas não significa que todas tenham sido selecionadas para a solução final. A escolha do algoritmo deve considerar os resultados experimentais e os critérios de avaliação definidos para o projeto.