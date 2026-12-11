# Critérios de sucesso

O sucesso do projeto será avaliado pela capacidade de produzir agrupamentos de atendimentos hospitalares que sejam tecnicamente consistentes, interpretáveis e úteis para compreender a heterogeneidade da população atendida.

Cada objetivo está descrito no formato de história de usuário (Como / Quero / Para / Objetivo), acompanhado de critérios de aceite. Os critérios distinguem a utilidade esperada para o cenário de negócio da qualidade técnica dos resultados.

!!! info "Origem e avaliação destes critérios"
    Os objetivos derivam do Canvas do Problema. Os critérios técnicos foram operacionalizados nos notebooks de modelagem e avaliação. A primeira iteração permitiu verificar quais critérios foram atendidos e quais limitações precisam ser tratadas em uma nova etapa de modelagem.

    Os resultados apresentados nesta página correspondem à primeira iteração. Os limiares quantitativos utilizados na avaliação foram registrados no notebook 05, mas nem todos haviam sido pactuados previamente como critérios de sucesso. Por isso, devem ser interpretados como parâmetros operacionais dessa avaliação, e não como metas originalmente estabelecidas antes da modelagem.

## Visão geral

| # | Objetivo de negócio | Solicitante | Entrega principal | Situação |
|:---|:---|:---|:---|:---|
| **1** | Identificar perfis de atendimentos hospitalares | Direção Hospitalar | Agrupamentos de atendimentos e comparação entre soluções de *clustering* | ⚠️ Parcialmente atendido |
| **2** | Caracterizar os perfis identificados | Gestão Assistencial | Descrição das características de cada grupo | ⚠️ Parcialmente atendido |
| **3** | Compreender diferenças nos padrões de utilização e reinternação | Equipe Multiprofissional | Comparação de utilização dos serviços e distribuição de reinternação entre grupos | ⚠️ Parcialmente atendido |
| **4** | Disponibilizar os resultados em formato consultável | Gestão da Informação / TI | Aplicação para consulta e atribuição de novos atendimentos | 🔄 Em desenvolvimento |

---

## 1. Identificar perfis de atendimentos hospitalares

???+ warning "Objetivo 1 — parcialmente atendido na primeira iteração"

    **Como** Direção Hospitalar  
    **Quero** identificar grupos de atendimentos com características semelhantes  
    **Para** compreender melhor a heterogeneidade dos atendimentos realizados  
    **Objetivo** produzir uma segmentação que permita analisar a população atendida para além dos indicadores agregados.

    **Critérios de aceite:**

    - [x] **Agrupamentos identificáveis** — o processo de modelagem produziu soluções de *clustering* e permitiu selecionar uma configuração com três grupos de atendimentos.
    - [ ] **Qualidade da separação** — as soluções foram comparadas por métricas de avaliação de agrupamento. A solução principal, baseada no algoritmo BIRCH, apresentou Silhouette de aproximadamente 0,127, abaixo do limiar de 0,25 utilizado na avaliação.
    - [x] **Distribuição dos atendimentos** — os três grupos apresentaram proporções de 55,7%, 36,9% e 7,4%, respectivamente. Todos superaram o mínimo de 5% estabelecido para o menor grupo, sem concentração superior a 60% em um único agrupamento.
    - [ ] **Coerência dos resultados** — embora tenham sido identificadas diferenças entre os grupos, especialmente em variáveis administrativas e de admissão, a baixa separação e as diferenças limitadas nas medidas de utilização não permitem considerar a segmentação suficientemente consistente para a finalidade de negócio pretendida.

    **Resultado da primeira iteração:** o BIRCH foi selecionado como solução principal, com três grupos e Silhouette aproximada de 0,127. A distribuição dos atendimentos foi considerada adequada pelos critérios utilizados, mas a qualidade da separação permaneceu limitada.

    **Entrega:** comparação de algoritmos e configurações, identificação da solução selecionada e base com os identificadores dos atendimentos e seus respectivos grupos.

    **Entrega produzida:** [varredura e escolha do modelo](modelagem.md#os-algoritmos-comparados) · `data/processed/segmentos.csv` · `models/selecionado.json`

## 2. Caracterizar os perfis identificados

???+ warning "Objetivo 2 — parcialmente atendido na primeira iteração"

    **Como** Gestão Assistencial  
    **Quero** conhecer as características que distinguem cada grupo de atendimentos  
    **Para** compreender quais combinações de características estão associadas aos diferentes perfis  
    **Objetivo** transformar os agrupamentos estatísticos em descrições compreensíveis para a discussão sobre a população atendida.

    **Critérios de aceite:**

    - [x] **Caracterização dos grupos** — os três agrupamentos foram descritos por suas principais características demográficas, clínicas e de utilização dos serviços.
    - [x] **Identificação de diferenças** — foram identificadas diferenças entre os grupos, principalmente em variáveis relacionadas à origem e ao tipo de admissão.
    - [ ] **Interpretabilidade** — os grupos puderam ser descritos, mas as diferenças observadas não demonstraram, nesta primeira iteração, uma segmentação suficientemente clara e substantiva para sustentar sua interpretação como perfis assistenciais distintos.
    - [x] **Consistência da interpretação** — as descrições foram construídas a partir dos padrões efetivamente observados nos dados, sem atribuir diagnósticos ou condições que a base não permite afirmar.

    **Resultado da primeira iteração:** foram caracterizados três grupos. A idade mediana aproximada foi de 65 anos nos três agrupamentos, e o diagnóstico circulatório foi o mais frequente em todos. As diferenças mais evidentes envolveram variáveis administrativas e de admissão, o que limita a interpretação dos grupos como perfis clínicos ou assistenciais distintos.

    **Entrega:** perfil descritivo dos agrupamentos, com tabelas e visualizações que apoiem a interpretação dos resultados.

    **Entrega produzida:** [os três segmentos](modelagem.md#os-tres-segmentos)

## 3. Compreender diferenças nos padrões de utilização e reinternação

???+ warning "Objetivo 3 — parcialmente atendido na primeira iteração"

    **Como** Equipe Multiprofissional  
    **Quero** comparar os padrões de utilização dos serviços e a distribuição de reinternação entre os grupos  
    **Para** compreender como esses aspectos se apresentam nos diferentes perfis de atendimentos  
    **Objetivo** acrescentar uma perspectiva de análise sobre a utilização hospitalar e a reinternação histórica.

    **Critérios de aceite:**

    - [ ] **Padrões de utilização** — os grupos foram comparados quanto a variáveis como tempo de internação, quantidade de medicamentos, procedimentos e atendimentos anteriores. Entretanto, as diferenças observadas apresentaram tamanhos de efeito reduzidos e não atingiram o critério de relevância prática adotado na avaliação.
    - [x] **Distribuição de reinternação** — foram apresentadas as proporções de atendimentos com situação de reinternação `NO`, `<30` e `>30` em cada grupo.
    - [x] **Comparação entre grupos** — as diferenças observadas foram examinadas com apoio de testes estatísticos e medidas de tamanho de efeito, considerando as limitações dos dados.
    - [x] **Separação entre agrupamento e caracterização** — as variáveis de reinternação permaneceram externas à formação dos grupos, sendo utilizadas somente na caracterização posterior.

    **Resultado da primeira iteração:** a proporção de reinternação em menos de 30 dias foi de 11,9% no grupo A, 10,7% no grupo B e 10,9% no grupo C. A razão entre a maior e a menor proporção foi de 1,11, abaixo do valor de 1,25 utilizado como referência na avaliação. As medidas de utilização também apresentaram tamanhos de efeito reduzidos: nenhuma das quatro medidas examinadas atingiu ε² de 0,06.

    **Entrega:** análise comparativa dos padrões de utilização dos serviços e das distribuições de reinternação entre os agrupamentos.

    **Entrega produzida:** análises comparativas no notebook de avaliação e caracterização dos grupos.

    **Análise complementar:** as regras de associação foram exploradas para identificar padrões de coocorrência na base. Elas não representam características específicas dos grupos A, B e C e, portanto, não substituem a comparação entre os agrupamentos. Os resultados dessa análise são apresentados em [Regras de associação](modelagem.md#regras-de-associacao) e em `data/processed/regras_associacao.csv`.

## 4. Disponibilizar os resultados em formato consultável

???+ info "Objetivo 4 — em desenvolvimento"

    **Como** Gestão da Informação / TI  
    **Quero** consultar o grupo ao qual um atendimento concluído mais se assemelha  
    **Para** acessar os resultados da segmentação sem precisar executar os notebooks de análise  
    **Objetivo** tornar os resultados do projeto acessíveis por meio de uma aplicação de consulta.

    **Critérios de aceite:**

    - [ ] **Atribuição de novo atendimento** — a aplicação deve receber os atributos de um atendimento concluído e atribuí-lo a um dos grupos identificados pelo modelo.
    - [x] **Reprodução do pré-processamento** — o pré-processador utilizado na preparação dos dados foi persistido, permitindo sua reutilização na transformação de novos atendimentos.
    - [ ] **Apresentação do resultado** — a consulta deve apresentar o grupo atribuído e suas características, incluindo a distribuição histórica de reinternação correspondente.
    - [ ] **Validação das entradas** — os valores informados devem respeitar as categorias e os limites definidos para os atributos utilizados pelo modelo.
    - [x] **Reprodutibilidade dos artefatos** — o pré-processador, a descrição dos atributos e o modelo selecionado foram persistidos para permitir a reprodução do processo de atribuição.

    **Situação atual:** os artefatos necessários à aplicação foram produzidos. A implementação da interface e do fluxo de consulta está em desenvolvimento.

    **Entrega prevista:** aplicação interativa para consulta de atendimentos concluídos, apoiada pelos artefatos persistidos do pré-processamento e da modelagem.

---

## Critérios de sucesso técnico

Além dos objetivos de negócio, a solução de *clustering* foi avaliada segundo critérios técnicos que permitem justificar a escolha do modelo e examinar sua consistência.

Na primeira iteração, foram utilizados os seguintes parâmetros de avaliação:

| Dimensão | Critério operacional utilizado | Resultado da primeira iteração | Situação |
|:---|:---|:---|:---|
| **Quantidade de grupos** | Entre 3 e 8 grupos | 3 grupos | Atendido |
| **Distribuição** | Maior grupo com até 60% e menor grupo com pelo menos 5% dos atendimentos | Maior: 55,7%; menor: 7,4% | Atendido |
| **Qualidade dos agrupamentos** | Silhouette ≥ 0,25 | Aproximadamente 0,127 | Não atendido |
| **Utilização dos serviços** | Pelo menos 2 das 4 medidas com ε² ≥ 0,06 | Nenhuma das quatro medidas atingiu o limiar | Não atendido |
| **Reinternação** | Razão entre a maior e a menor proporção de reinternação `<30` ≥ 1,25 | Razão de 1,11 | Não atendido |
| **Fidelidade do modelo auxiliar** | RF surrogate ≥ 0,85 | 97,3% de fidelidade aos rótulos do BIRCH | Atendido |
| **Estabilidade** | ARI médio ≥ 0,60 | ARI médio de 0,688 | Atendido |
| **Capacidade de atribuição** | Disponibilidade de mecanismo de atribuição de novos atendimentos | BIRCH disponibiliza `predict` | Atendido |

**Síntese da avaliação:** cinco dos oito critérios operacionais foram atendidos. Os critérios relacionados à qualidade da separação, à diferenciação dos padrões de utilização e à distribuição de reinternação não foram alcançados.

A Silhouette de aproximadamente 0,127 indica separação limitada entre os grupos. Embora o modelo tenha apresentado estabilidade razoável nas variações examinadas e o modelo auxiliar tenha reproduzido seus rótulos com fidelidade de 97,3%, esses resultados não demonstram, por si só, que os agrupamentos sejam clinicamente relevantes ou úteis para a gestão assistencial.

Os resultados dos testes de Kruskal-Wallis também exigem atenção à magnitude das diferenças. Embora tenham sido observados valores de *p* muito pequenos, os tamanhos de efeito foram reduzidos: dias de internação (ε² = 0,001), medicamentos (ε² = 0,008), procedimentos laboratoriais (ε² = 0,056) e internações anteriores (ε² = 0,004). Assim, a significância estatística não deve ser confundida com relevância prática.

O ARI médio de 0,688 indica consistência razoável dos agrupamentos nas variações examinadas. Já a fidelidade de 97,3% do modelo auxiliar representa sua capacidade de reproduzir os rótulos gerados pelo BIRCH, e não uma medida de acurácia clínica ou de validade dos perfis.

!!! warning "Decisão da primeira iteração"
    A avaliação concluiu pela necessidade de **iterar mais**. A solução produziu agrupamentos reproduzíveis e com distribuição aceitável, mas não demonstrou diferenciação suficiente nos padrões de utilização e reinternação, nem qualidade de separação compatível com o parâmetro utilizado.

    Portanto, os três grupos devem ser tratados como uma segmentação exploratória da base, e não como perfis assistenciais validados. Uma nova iteração deverá investigar alternativas de preparação dos dados, representação das variáveis e algoritmos de agrupamento.

## Critérios de negócio e limites de interpretação

Os resultados deste projeto devem ser compreendidos como subsídios para análise e discussão sobre os perfis de atendimentos, não como recomendações clínicas ou decisões automatizadas de cuidado.

A base utilizada é histórica, referente a hospitais dos Estados Unidos entre 1999 e 2008. Portanto, os agrupamentos não podem ser tratados como representação atual da população hospitalar brasileira nem como referência direta para protocolos assistenciais.

A reinternação será utilizada exclusivamente para caracterizar os grupos depois da modelagem. Sua distribuição poderá revelar diferenças entre os agrupamentos, mas não permitirá afirmar que pertencer a determinado grupo causa ou prevê uma reinternação.

As regras de associação identificam coocorrências entre características presentes nos registros. Não representam relações causais, previsões individuais ou, necessariamente, características específicas dos grupos produzidos pelo *clustering*.

Por fim, a aplicação será destinada à consulta de atendimentos concluídos, uma vez que o conjunto de atributos inclui informações disponíveis somente após o encerramento da internação, como o destino da alta. A possibilidade de atribuir novos atendimentos ao modelo não significa que a segmentação tenha sido validada para uso operacional ou clínico.