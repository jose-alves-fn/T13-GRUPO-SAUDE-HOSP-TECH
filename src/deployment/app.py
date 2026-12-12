"""Aplicação Streamlit: identificador de perfis de atendimentos de pacientes com diabetes.

Execute com `uv run invoke app` ou `uv run streamlit run src/deployment/app.py`.

O usuário informa o que sabe de um atendimento; a aplicação encaixa o atendimento no perfil mais parecido e mostra
como é esse perfil. O resultado se atualiza a cada campo preenchido. Os perfis DESCREVEM atendimentos: a reinternação
mostrada é a frequência histórica do grupo, não a chance de um paciente específico ser reinternado.
"""

import re
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # raiz do projeto, para importar `src`

from src.deployment import atribuicao as atr  # noqa: E402

SEXO = {"Female": "Feminino", "Male": "Masculino"}
RACA = {"AfricanAmerican": "Afro-americana", "Asian": "Asiática", "Caucasian": "Caucasiana", "Hispanic": "Hispânica",
        "Other": "Outra", "Não informada": "Não informada"}
SIM_NAO = {1: "Sim", 0: "Não"}
TRADUCOES = {"sexo": SEXO, "raca": RACA, "usou_insulina": SIM_NAO, "usou_metformina": SIM_NAO, "alterou_medicacao": SIM_NAO}

ROTULOS = {  # coluna -> (rótulo na tela, texto de ajuda)
    "faixa_etaria": ("Faixa etária", None),
    "sexo": ("Sexo", None),
    "raca": ("Raça", None),
    "grupo_diagnostico_principal": ("Grupo do diagnóstico principal", "Grande grupo clínico (CID-9) do diagnóstico principal."),
    "qtd_diagnosticos": ("Diagnósticos registrados", "Quantidade de diagnósticos do atendimento."),
    "qtd_grupos_diagnostico": ("Grupos clínicos distintos", "De 1 a 3: quantos grupos diferentes aparecem nos 3 diagnósticos."),
    "qtd_medicamentos": ("Medicamentos administrados", "Total de medicamentos no atendimento."),
    "qtd_medicamentos_diabetes": ("Medicamentos para diabetes", "Quantos medicamentos para diabetes estavam em uso."),
    "usou_insulina": ("Usou insulina", None),
    "usou_metformina": ("Usou metformina", None),
    "alterou_medicacao": ("Alteração de medicação", None),
    "qtd_atendimentos_ambulatoriais": ("Ambulatoriais no ano anterior", "Atendimentos ambulatoriais no ano anterior."),
    "qtd_atendimentos_emergenciais": ("Emergências no ano anterior", "Atendimentos de emergência no ano anterior."),
    "qtd_internacoes_anteriores": ("Internações no ano anterior", "Internações no ano anterior."),
    "dias_internacao": ("Dias de internação", None),
    "qtd_procedimentos": ("Procedimentos", "Procedimentos, sem contar os laboratoriais."),
    "qtd_procedimentos_laboratoriais": ("Procedimentos laboratoriais", None),
    "tipo_admissao": ("Tipo de admissão", None),
    "origem_admissao": ("Origem da admissão", None),
    "destino_alta": ("Destino da alta", None),
    "resultado_hemoglobina_glicada": ("Hemoglobina glicada (A1C)", "\"Sem exame\" quando o exame não foi feito."),
    "resultado_maximo_glicemia": ("Glicemia máxima", "\"Sem exame\" quando o exame não foi feito."),
    "idade_aprox": ("Idade", None),
}

PRINCIPAIS = [  # (ícone, título, colunas) sempre visíveis
    ("👤", "Paciente", ["faixa_etaria", "sexo"]),
    ("🩺", "Diagnóstico", ["grupo_diagnostico_principal"]),
    ("🏥", "Internação", ["tipo_admissao", "dias_internacao", "qtd_medicamentos"]),
]
DETALHES = [  # (ícone, título, colunas) dentro de blocos que abrem ao clicar
    ("🧬", "Mais sobre o paciente e os diagnósticos", ["raca", "qtd_diagnosticos", "qtd_grupos_diagnostico"]),
    ("💊", "Medicação", ["qtd_medicamentos_diabetes", "usou_insulina", "usou_metformina", "alterou_medicacao"]),
    ("📈", "Histórico no ano anterior", ["qtd_atendimentos_ambulatoriais", "qtd_atendimentos_emergenciais", "qtd_internacoes_anteriores"]),
    ("🛏️", "Mais sobre a internação", ["qtd_procedimentos", "qtd_procedimentos_laboratoriais", "origem_admissao", "destino_alta",
                                       "resultado_hemoglobina_glicada", "resultado_maximo_glicemia"]),
]

EXEMPLOS = {  # botões que preenchem o formulário
    "👵 Idosa, internação longa": {
        "faixa_etaria": "[70-80)", "sexo": "Female", "grupo_diagnostico_principal": "Circulatório", "tipo_admissao": "Emergência",
        "dias_internacao": 9, "qtd_medicamentos": 25, "qtd_procedimentos_laboratoriais": 60, "qtd_internacoes_anteriores": 3,
        "qtd_medicamentos_diabetes": 2, "usou_insulina": 1, "alterou_medicacao": 1, "resultado_hemoglobina_glicada": ">8"},
    "🧑 Adulto jovem, eletiva": {
        "faixa_etaria": "[30-40)", "sexo": "Male", "grupo_diagnostico_principal": "Diabetes", "tipo_admissao": "Eletiva",
        "dias_internacao": 2, "qtd_medicamentos": 8, "qtd_procedimentos": 0, "qtd_internacoes_anteriores": 0,
        "qtd_medicamentos_diabetes": 1, "usou_metformina": 1, "usou_insulina": 0, "destino_alta": "Domicílio"},
}

CORES = ["#6366F1", "#14B8A6", "#F59E0B", "#EC4899", "#0EA5E9"]  # uma cor por perfil
COR_REINT = {"reint_NO": "#22C55E", "reint_>30": "#F59E0B", "reint_<30": "#EF4444"}

CSS = """
<style>
  .block-container {padding-top: 1.6rem; max-width: 1320px;}
  /* topo */
  .hero {position: relative; overflow: hidden; color: #fff; padding: 1.7rem 2rem; border-radius: 22px; margin-bottom: 1.3rem;
         background: radial-gradient(circle at 92% 18%, rgba(255,255,255,.28) 0, rgba(255,255,255,0) 38%),
                     radial-gradient(circle at 8% 120%, rgba(255,255,255,.22) 0, rgba(255,255,255,0) 40%),
                     linear-gradient(115deg, #4f46e5 0%, #0ea5e9 58%, #14b8a6 100%);
         box-shadow: 0 10px 30px rgba(79,70,229,.28);}
  .hero h1 {margin: 0; padding: 0; font-size: 2rem; line-height: 1.15; color: #fff;}
  .hero p {margin: .5rem 0 .9rem 0; font-size: 1.04rem; opacity: .94; max-width: 62rem;}
  .chip {display: inline-block; background: rgba(255,255,255,.2); border: 1px solid rgba(255,255,255,.35); padding: .22rem .75rem;
         border-radius: 999px; font-size: .84rem; margin-right: .45rem; backdrop-filter: blur(4px);}
  /* cartões e blocos */
  div[data-testid="stVerticalBlockBorderWrapper"] {border-radius: 18px; box-shadow: 0 4px 18px rgba(99,102,241,.10);}
  .sec {display: flex; align-items: center; gap: .55rem; margin: .5rem 0 .2rem 0; font-weight: 700; font-size: 1.04rem;}
  .sec .ic {display: inline-flex; width: 1.9rem; height: 1.9rem; align-items: center; justify-content: center; border-radius: 10px;
            background: linear-gradient(135deg, rgba(99,102,241,.2), rgba(20,184,166,.2));}
  details[data-testid="stExpander"] {border-radius: 14px; border: 1px solid rgba(99,102,241,.25); background: rgba(99,102,241,.04);}
  /* resultado */
  .perfil {color: #fff; padding: 1.3rem 1.6rem; border-radius: 20px; margin-bottom: .9rem; position: relative; overflow: hidden;
           background: radial-gradient(circle at 95% 10%, rgba(255,255,255,.28) 0, rgba(255,255,255,0) 40%),
                       linear-gradient(135deg, var(--cor), color-mix(in srgb, var(--cor) 55%, #1e1b4b));
           box-shadow: 0 10px 28px color-mix(in srgb, var(--cor) 40%, transparent);}
  .perfil .rot {text-transform: uppercase; letter-spacing: .12em; font-size: .72rem; opacity: .85;}
  .perfil .nome {font-size: 2.5rem; font-weight: 800; line-height: 1.05; margin: .15rem 0 .6rem 0;}
  .grade3 {display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; margin-bottom: .9rem;}
  .tile {border-radius: 16px; padding: .85rem 1.05rem; background: rgba(127,127,127,.08); border-top: 5px solid var(--c);}
  .tile .t {font-size: .82rem; opacity: .75;}
  .tile .v {font-size: 1.45rem; font-weight: 750; line-height: 1.2; margin-top: .15rem;}
  .tile .s {font-size: .82rem; opacity: .7;}
  .rcard {border-radius: 16px; padding: .95rem 1.1rem; background: color-mix(in srgb, var(--c) 10%, transparent); border: 1px solid color-mix(in srgb, var(--c) 40%, transparent);}
  .rcard .rt {font-weight: 650; font-size: .9rem;}
  .rcard .rv {font-size: 2.1rem; font-weight: 800; color: var(--c); line-height: 1.15;}
  .rcard .rd {font-size: .82rem; opacity: .8; margin-bottom: .5rem;}
  .barra {height: 10px; border-radius: 6px; background: rgba(127,127,127,.18); overflow: hidden; margin-top: .3rem;}
  .barra > div {height: 100%; border-radius: 6px; background: var(--c);}
  .barra.base > div {background: rgba(127,127,127,.55);}
  .rl {font-size: .72rem; opacity: .6; margin-top: .25rem;}
  .comp {display: grid; grid-template-columns: 11.5rem 1fr; gap: .15rem .9rem; align-items: center; padding: .55rem 0;
         border-bottom: 1px solid rgba(127,127,127,.18);}
  .comp .lab {font-weight: 600; font-size: .9rem;}
  .comp .tag {font-size: .68rem; padding: .05rem .45rem; border-radius: 999px; margin-left: .35rem; font-weight: 600;}
  .tag.inf {background: rgba(34,197,94,.18); color: #15803d;}
  .tag.comp {background: rgba(245,158,11,.2); color: #b45309;}
  .lin {display: grid; grid-template-columns: 3.4rem 1fr 2.4rem; gap: .5rem; align-items: center; font-size: .76rem;}
  .lin .barra {margin-top: 0; height: 8px;}
  .lin b {text-align: right;}
  .vazio {border-radius: 22px; padding: 2rem 1.8rem; text-align: center; border: 2px dashed rgba(99,102,241,.45);
          background: linear-gradient(135deg, rgba(99,102,241,.07), rgba(20,184,166,.07));}
  .vazio h3 {margin: 0 0 .4rem 0;}
  .passos {display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; margin-top: 1.2rem; text-align: left;}
  .passo {border-radius: 16px; padding: .9rem 1rem; background: rgba(127,127,127,.08);}
  .passo .n {display: inline-flex; width: 1.7rem; height: 1.7rem; align-items: center; justify-content: center; border-radius: 50%;
             color: #fff; font-weight: 700; margin-bottom: .35rem; background: linear-gradient(135deg, #6366f1, #14b8a6);}
  /* botões de − e + dos campos numéricos (o do próprio Streamlit não funciona com o campo vazio) */
  [data-testid="stNumberInputStepUp"], [data-testid="stNumberInputStepDown"] {display: none;}
  [class*="st-key-menos_"] button, [class*="st-key-mais_"] button {min-height: 2.5rem; font-weight: 700; border-radius: 10px;}
  @media (max-width: 900px) {.grade3, .passos {grid-template-columns: 1fr;} .comp {grid-template-columns: 1fr;}}
</style>
"""


@st.cache_resource(show_spinner="Carregando modelo e base...")
def artefatos() -> atr.Artefatos:
    return atr.carregar()


def pt(valor: float, casas: int = 1) -> str:
    """Percentual em português: 0.557 -> 55,7%."""
    return f"{valor * 100:.{casas}f}%".replace(".", ",")


def humanizar(texto: str) -> str:
    """Troca nomes de coluna pelos rótulos da tela e deixa os números em português."""
    for col in sorted(ROTULOS, key=len, reverse=True):
        texto = texto.replace(col, ROTULOS[col][0])
    texto = re.sub(r"=(?=\S)", " = ", texto)
    return re.sub(r"(\d)\.(\d)σ", r"\1,\2σ", texto)


def valor_legivel(col: str, valor):
    """Valor como o usuário entende: Female -> Feminino, 1 -> Sim."""
    return TRADUCOES.get(col, {}).get(valor, valor)


# ---------- campos do formulário ----------

def passo(a: atr.Artefatos, col: str, delta: int) -> None:
    """Botões − e +: com o campo vazio, preenchem com o valor típico (o "ex." do campo) e depois somam ou subtraem 1."""
    minimo, maximo = a.limites[col]
    atual = st.session_state.get(col)
    novo = round(a.tipicos[col]) if atual is None else atual + delta
    st.session_state[col] = int(min(maximo, max(minimo, novo)))


def campo(a: atr.Artefatos, col: str) -> None:
    """Desenha o campo de uma coluna. Vazio = não informado."""
    rotulo, ajuda = ROTULOS[col]
    if col in a.binarias:
        st.segmented_control(rotulo, [1, 0], selection_mode="single", format_func=lambda v: SIM_NAO[v], key=col, help=ajuda)
    elif col in a.categorias:
        opcoes = a.categorias[col]
        formato = lambda v: valor_legivel(col, v)  # noqa: E731
        if len(opcoes) <= 10 and col not in ("origem_admissao", "destino_alta", "grupo_diagnostico_principal"):
            st.pills(rotulo, opcoes, selection_mode="single", format_func=formato, key=col, help=ajuda)
        else:
            st.selectbox(rotulo, opcoes, index=None, placeholder="Escolha uma opção", format_func=formato, key=col, help=ajuda)
    else:
        minimo, maximo = a.limites[col]
        campo_num, menos, mais = st.columns([8, 1.2, 1.2], vertical_alignment="bottom", gap="small")
        campo_num.number_input(rotulo, min_value=int(minimo), max_value=int(maximo), value=None, step=1, key=col,
                               placeholder=f"ex.: {a.tipicos[col]:.0f}",
                               help=f"Entre {minimo:.0f} e {maximo:.0f}. Digite o valor ou use − e +." + (f" {ajuda}" if ajuda else ""))
        menos.button("−", key=f"menos_{col}", on_click=passo, args=(a, col, -1), width="stretch")
        mais.button("+", key=f"mais_{col}", on_click=passo, args=(a, col, 1), width="stretch")


def preencher_exemplo(colunas: list, valores: dict) -> None:
    """Callback dos botões de exemplo: limpa o formulário e coloca os valores."""
    for c in colunas:
        st.session_state[c] = valores.get(c)


def limpar(colunas: list) -> None:
    for c in colunas:
        st.session_state[c] = None


def titulo_bloco(icone: str, titulo: str) -> None:
    st.markdown(f'<div class="sec"><span class="ic">{icone}</span>{titulo}</div>', unsafe_allow_html=True)


# ---------- partes do resultado ----------

def faixa_ressalva(a: atr.Artefatos) -> None:
    """Mostra a decisão do notebook 05 junto do resultado."""
    av = a.avaliacao
    if av is None:
        st.warning("Não encontrei `reports/05-avaliacao.json`: a avaliação do modelo (notebook 05) não está registrada.")
    elif not av["aprovado"]:
        st.warning("**Modelo ainda não aprovado pela avaliação (05).** Use o resultado como exploração, não como conclusão.")
        with st.expander("Ver critérios da avaliação"):
            tabela = pd.DataFrame(av["criterios"]).rename(columns={"critério": "Critério", "atende": "Atende?", "crítico": "Crítico?"})
            st.dataframe(tabela.replace({True: "Sim", False: "Não"}), hide_index=True)
            st.caption(f"Próxima ação registrada no 05: {av['proxima_acao']}.")


def descricao(ref: pd.Series) -> str:
    """Frase curta que diz o que é o perfil, montada com os dados dele (muda sozinha se o modelo for retreinado)."""
    tipo, origem = ref["tipo_mais_comum"].lower(), ref["origem_mais_comum"].lower()
    if "não informad" in tipo and "não informad" in origem:
        return (f"Atendimentos **sem registro de como o paciente chegou**: o tipo de admissão não foi informado em {pt(ref['tipo_parte'], 0)} "
                f"e a origem em {pt(ref['origem_parte'], 0)}. É um perfil definido mais pela falta dessa informação do que por um tipo de paciente.")
    return (f"Atendimentos que chegam principalmente por **{tipo}** ({pt(ref['tipo_parte'], 0)}), "
            f"com origem em **{origem}** ({pt(ref['origem_parte'], 0)}).")


def cartoes_perfis(a: atr.Artefatos) -> None:
    """Um cartão por perfil, com a explicação de o que é cada um."""
    colunas = st.columns(len(a.perfis))
    for i, (coluna, perfil) in enumerate(zip(colunas, a.perfis)):
        ref, cor = a.referencia.loc[perfil], CORES[i % len(CORES)]
        with coluna:
            st.markdown(f'<div class="tile" style="--c:{cor}"><div class="t">{pt(ref["participacao"])} dos atendimentos</div>'
                        f'<div class="v" style="color:{cor}">{perfil}</div></div>', unsafe_allow_html=True)
            st.markdown(descricao(ref))


def tela_vazia(a: atr.Artefatos) -> None:
    st.markdown(
        '<div class="vazio"><h3>Nenhum atendimento informado ainda</h3>'
        "<div style='opacity:.8'>O resultado aparece aqui assim que você preencher o primeiro campo.</div>"
        '<div class="passos">'
        '<div class="passo"><div class="n">1</div><br><b>Informe o que sabe</b><br>Use um exemplo ou preencha os campos ao lado. Não precisa preencher tudo.</div>'
        '<div class="passo"><div class="n">2</div><br><b>Veja o perfil</b><br>O atendimento é encaixado no perfil mais parecido, na hora.</div>'
        '<div class="passo"><div class="n">3</div><br><b>Compare</b><br>Veja como o caso se compara ao perfil e como foi a reinternação histórica do grupo.</div>'
        "</div></div>", unsafe_allow_html=True)
    st.markdown("#### Os perfis encontrados")
    cartoes_perfis(a)


def cartao_perfil(perfil: str, ref: pd.Series, cor: str) -> None:
    st.markdown(
        f'<div class="perfil" style="--cor:{cor}"><div class="rot">Perfil identificado</div><div class="nome">{perfil}</div>'
        f'<span class="chip">{pt(ref["participacao"])} dos atendimentos da base</span>'
        f'<span class="chip">diagnóstico mais comum: {ref["diagnostico_principal"]}</span>'
        f'<div style="margin-top:.7rem;opacity:.95">{descricao(ref).replace("**", "")}</div></div>'
        '<div class="grade3">'
        f'<div class="tile" style="--c:{cor}"><div class="t">👥 Atendimentos no perfil</div><div class="v">{ref["atendimentos"]:,.0f}'.replace(",", ".")
        + f'</div></div>'
        f'<div class="tile" style="--c:{cor}"><div class="t">🚑 Admissão mais comum</div><div class="v">{ref["tipo_mais_comum"]}</div>'
        f'<div class="s">{pt(ref["tipo_parte"], 0)} dos atendimentos do perfil</div></div>'
        f'<div class="tile" style="--c:{cor}"><div class="t">🚪 Origem mais comum</div><div class="v">{ref["origem_mais_comum"]}</div>'
        f'<div class="s">{pt(ref["origem_parte"], 0)} dos atendimentos do perfil</div></div>'
        "</div>", unsafe_allow_html=True)


def comparacao_html(a: atr.Artefatos, resultado: pd.Series, informado: set, ref: pd.Series, base: pd.Series, cor: str) -> str:
    idade_caso = int(resultado["faixa_etaria"][1:].split("-")[0]) + 5
    linhas = [("Idade (ponto médio da faixa)", idade_caso, ref["idade_mediana"], base["idade_mediana"], "faixa_etaria" in informado)]
    linhas += [(ROTULOS[c][0], resultado[c], ref[c], base[c], c in informado) for c in atr.UTILIZACAO]
    html = ""
    for rotulo, caso, perfil, geral, foi_informado in linhas:
        maximo = max(float(caso), float(perfil), float(geral), 1.0)
        tag = '<span class="tag inf">informado</span>' if foi_informado else '<span class="tag comp">completado</span>'
        barras = "".join(
            f'<div class="lin"><span>{nome}</span><div class="barra" style="--c:{c}"><div style="width:{float(v) / maximo * 100:.1f}%"></div></div><b>{float(v):.0f}</b></div>'
            for nome, v, c in [("Caso", caso, cor), ("Perfil", perfil, "#94A3B8"), ("Base", geral, "#CBD5E1")])
        html += f'<div class="comp"><div class="lab">{rotulo}{tag}</div><div>{barras}</div></div>'
    return html


def cartoes_reinternacao(ref: pd.Series, base: pd.Series) -> str:
    itens = [("Não reinternou", "NO", "reint_NO"), ("Depois de 30 dias", ">30", "reint_>30"), ("Em até 30 dias", "<30", "reint_<30")]
    cartoes = ""
    for titulo, sigla, chave in itens:
        cor, v, b = COR_REINT[chave], ref[chave], base[chave]
        cartoes += (f'<div class="rcard" style="--c:{cor}"><div class="rt">{titulo} ({sigla.replace("<", "&lt;").replace(">", "&gt;")})</div>'
                    f'<div class="rv">{pt(v)}</div><div class="rd">{(v - b) * 100:+.1f} p.p. vs base inteira'.replace(".", ",") + "</div>"
                    f'<div class="barra"><div style="width:{v * 100:.1f}%"></div></div>'
                    f'<div class="barra base"><div style="width:{b * 100:.1f}%"></div></div>'
                    '<div class="rl">barra cinza = base inteira</div></div>')
    return f'<div class="grade3">{cartoes}</div>'


def mostrar_resultado(a: atr.Artefatos, resultado: pd.Series, informado: set) -> None:
    perfil = resultado["perfil"]
    cor = CORES[a.perfis.index(perfil) % len(CORES)]
    ref, base = a.referencia.loc[perfil], a.referencia.loc["Base inteira"]

    cartao_perfil(perfil, ref, cor)
    st.progress(len(informado) / len(a.colunas),
                text=f"{len(informado)} de {len(a.colunas)} campos informados; o restante foi completado pelo atendimento mais parecido.")
    if resultado.attrs.get("diferencas"):
        nomes_campos = ", ".join(ROTULOS[c][0] for c in resultado.attrs["diferencas"])
        st.info(f"Nenhum atendimento da base repete todas as categorias informadas ao mesmo tempo. Para completar o que ficou em branco, "
                f"usei o mais parecido, que difere em: **{nomes_campos}**. O que você informou foi mantido.")
    faixa_ressalva(a)

    aba_comp, aba_reint, aba_perfil, aba_todos, aba_dados = st.tabs(
        ["📊 Comparação com o perfil", "🔁 Reinternação histórica", "🧩 Como é o perfil", "🗂️ Todos os perfis", "📋 Dados usados"])

    with aba_todos:
        st.caption("O que é cada perfil, em uma frase. O perfil do seu caso é o "
                   f"**{perfil}**.")
        cartoes_perfis(a)

    with aba_comp:
        st.caption("Mediana de cada medida: este caso, o perfil e a base inteira. Valores *completados* vieram do atendimento mais parecido.")
        st.markdown(comparacao_html(a, resultado, informado, ref, base, cor), unsafe_allow_html=True)

    with aba_reint:
        st.caption("Como os atendimentos deste perfil terminaram, historicamente:")
        st.markdown(cartoes_reinternacao(ref, base), unsafe_allow_html=True)
        st.info("Esta é a **frequência histórica do grupo**. Não é a probabilidade de reinternação deste paciente: "
                "a reinternação não participou da formação dos perfis e este projeto não é um modelo de risco.")

    with aba_perfil:
        t = a.tracos.loc[perfil]
        st.markdown(f"**Mais presente neste perfil que na base:** {humanizar(t['categorias_sobre_representadas'])}")
        st.markdown(f"**Medidas acima da média da base:** {humanizar(t['acima_da_base'])}")
        st.markdown(f"**Medidas abaixo da média da base:** {humanizar(t['abaixo_da_base'])}")
        st.caption("σ = desvios-padrão em relação à média da base inteira. Nas categorias, o primeiro número é a parte do perfil e o segundo a da base.")
        perfis_ref = a.referencia.loc[a.perfis]
        iguais = [nome for chave, nome in [("idade_mediana", "idade mediana"), ("dias_internacao", "dias de internação"),
                                           ("qtd_medicamentos", "medicamentos"), ("qtd_internacoes_anteriores", "internações anteriores")]
                  if perfis_ref[chave].nunique() == 1]
        if iguais:
            st.warning(f"Os perfis têm a **mesma mediana** em: {', '.join(iguais)}. Por isso essas medidas não ajudam a distinguir um perfil do outro. "
                       "O que mais separa os perfis é a forma de admissão (tipo e origem). Isso é uma limitação do modelo atual.")
        tabela = a.referencia[["atendimentos", "participacao", "idade_mediana", "dias_internacao", "qtd_medicamentos",
                               "qtd_internacoes_anteriores", "tipo_mais_comum", "origem_mais_comum"]].rename(columns={
            "atendimentos": "Atendimentos", "participacao": "Participação", "idade_mediana": "Idade mediana",
            "dias_internacao": "Dias de internação", "qtd_medicamentos": "Medicamentos",
            "qtd_internacoes_anteriores": "Internações anteriores", "tipo_mais_comum": "Admissão mais comum",
            "origem_mais_comum": "Origem mais comum"})
        st.markdown("**Todos os perfis** (medianas, exceto participação)")
        st.dataframe(tabela.style.format({"Atendimentos": "{:,.0f}", "Participação": "{:.1%}", "Idade mediana": "{:.0f}",
                                          "Dias de internação": "{:.0f}", "Medicamentos": "{:.0f}", "Internações anteriores": "{:.0f}"}))

    with aba_dados:
        dados = pd.DataFrame({
            "Valor": [str(valor_legivel(c, resultado[c])) for c in a.colunas],
            "Origem": ["informado" if c in informado else "completado" for c in a.colunas],
        }, index=[ROTULOS[c][0] for c in a.colunas])
        st.dataframe(dados, height=420)


def main() -> None:
    st.set_page_config(page_title="Perfis de atendimentos · diabetes", page_icon="🩺", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)

    try:
        a = artefatos()
    except (FileNotFoundError, RuntimeError) as erro:
        st.error(f"Não consegui carregar o modelo: {erro}")
        st.stop()

    st.markdown(
        '<div class="hero"><h1>Perfis de atendimentos de pacientes com diabetes</h1>'
        "<p>Informe o que você sabe de um atendimento e veja de qual perfil ele mais se parece, "
        "como esse perfil é e como a reinternação se distribuiu nele.</p>"
        f'<span class="chip">🗂️ {len(a.df):,} atendimentos'.replace(",", ".") + "</span>"
        f'<span class="chip">🧩 {len(a.perfis)} perfis</span><span class="chip">🔢 {len(a.colunas)} características</span></div>',
        unsafe_allow_html=True)

    esquerda, direita = st.columns([5, 7], gap="large")

    with esquerda:
        with st.container(border=True):
            st.markdown("#### Dados do atendimento")
            st.caption("Comece por um exemplo ou preencha só o que souber. O resultado atualiza na hora.")
            botoes = st.columns([3, 3, 1.6])
            for coluna, (nome, valores) in zip(botoes, EXEMPLOS.items()):
                coluna.button(nome, on_click=preencher_exemplo, args=(a.colunas, valores), width="stretch")
            botoes[-1].button("Limpar", on_click=limpar, args=(a.colunas,), width="stretch", type="tertiary")

            for icone, titulo, colunas in PRINCIPAIS:
                titulo_bloco(icone, titulo)
                for col in colunas:
                    campo(a, col)
            st.markdown("<div style='height:.4rem'></div>", unsafe_allow_html=True)
            for icone, titulo, colunas in DETALHES:
                with st.expander(f"{icone}  {titulo}"):
                    for col in colunas:
                        campo(a, col)

    with direita:
        caso = {c: st.session_state[c] for c in a.colunas if st.session_state.get(c) is not None}
        if not caso:
            tela_vazia(a)
            return
        try:
            resultado = atr.classificar(a, caso)
        except ValueError as erro:
            st.error(str(erro))
            return
        mostrar_resultado(a, resultado, set(caso))


if __name__ == "__main__":
    main()
