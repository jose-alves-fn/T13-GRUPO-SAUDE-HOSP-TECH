"""Aplicação Streamlit: identificador de perfis de atendimentos de pacientes com diabetes.

Execute com `uv run invoke app` ou `uv run streamlit run src/deployment/app.py`.

O usuário informa o que sabe de um atendimento; a aplicação encaixa o atendimento no perfil mais parecido e mostra
como é esse perfil. Os perfis DESCREVEM atendimentos: a reinternação mostrada é a frequência histórica do grupo,
não a chance de um paciente específico ser reinternado.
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

ESSENCIAIS = ["faixa_etaria", "sexo", "grupo_diagnostico_principal", "tipo_admissao", "dias_internacao", "qtd_medicamentos"]
DETALHES = [  # (título do bloco, colunas)
    ("Mais sobre o paciente e os diagnósticos", ["raca", "qtd_diagnosticos", "qtd_grupos_diagnostico"]),
    ("Medicação", ["qtd_medicamentos_diabetes", "usou_insulina", "usou_metformina", "alterou_medicacao"]),
    ("Histórico no ano anterior", ["qtd_atendimentos_ambulatoriais", "qtd_atendimentos_emergenciais", "qtd_internacoes_anteriores"]),
    ("Mais sobre a internação", ["qtd_procedimentos", "qtd_procedimentos_laboratoriais", "origem_admissao", "destino_alta",
                                 "resultado_hemoglobina_glicada", "resultado_maximo_glicemia"]),
]

EXEMPLOS = {  # botões que preenchem o formulário
    "Idosa, internação longa": {
        "faixa_etaria": "[70-80)", "sexo": "Female", "grupo_diagnostico_principal": "Circulatório", "tipo_admissao": "Emergência",
        "dias_internacao": 9, "qtd_medicamentos": 25, "qtd_procedimentos_laboratoriais": 60, "qtd_internacoes_anteriores": 3,
        "qtd_medicamentos_diabetes": 2, "usou_insulina": 1, "alterou_medicacao": 1, "resultado_hemoglobina_glicada": ">8"},
    "Adulto jovem, internação eletiva": {
        "faixa_etaria": "[30-40)", "sexo": "Male", "grupo_diagnostico_principal": "Diabetes", "tipo_admissao": "Eletiva",
        "dias_internacao": 2, "qtd_medicamentos": 8, "qtd_procedimentos": 0, "qtd_internacoes_anteriores": 0,
        "qtd_medicamentos_diabetes": 1, "usou_metformina": 1, "usou_insulina": 0, "destino_alta": "Domicílio"},
}

CORES = ["#2563EB", "#0D9488", "#D97706", "#7C3AED", "#DB2777"]  # uma cor por perfil

CSS = """
<style>
  .block-container {padding-top: 2.2rem; max-width: 1280px;}
  .hero {background: linear-gradient(135deg, #0f766e 0%, #2563eb 100%); color: #fff; padding: 1.5rem 1.8rem;
         border-radius: 18px; margin-bottom: 1.2rem;}
  .hero h1 {margin: 0; padding: 0; font-size: 1.9rem; color: #fff;}
  .hero p {margin: .4rem 0 0 0; font-size: 1.02rem; opacity: .92;}
  .perfil {border-left: 8px solid var(--cor); background: rgba(127,127,127,.08); border-radius: 14px;
           padding: 1rem 1.3rem; margin-bottom: .8rem;}
  .perfil .nome {font-size: 1.9rem; font-weight: 700; line-height: 1.1;}
  .perfil .sub {opacity: .8; margin-top: .3rem;}
  .vazio {border: 2px dashed rgba(127,127,127,.4); border-radius: 16px; padding: 2rem 1.6rem; text-align: center;}
  .vazio h3 {margin-top: 0;}
  div[data-testid="stMetric"] {background: rgba(127,127,127,.08); border-radius: 12px; padding: .7rem 1rem;}
  div[data-testid="stForm"] {border-radius: 16px;}
</style>
"""


@st.cache_resource(show_spinner="Carregando modelo e base...")
def artefatos() -> atr.Artefatos:
    return atr.carregar()


def humanizar(texto: str) -> str:
    """Troca nomes de coluna pelos rótulos da tela e deixa os números em português."""
    for col in sorted(ROTULOS, key=len, reverse=True):
        texto = texto.replace(col, ROTULOS[col][0])
    texto = re.sub(r"=(?=\S)", " = ", texto)
    return re.sub(r"(\d)\.(\d)σ", r"\1,\2σ", texto)


TRADUCOES = {"sexo": SEXO, "raca": RACA, "usou_insulina": SIM_NAO, "usou_metformina": SIM_NAO, "alterou_medicacao": SIM_NAO}


def valor_legivel(col: str, valor):
    """Valor como o usuário entende: Female -> Feminino, 1 -> Sim."""
    return TRADUCOES.get(col, {}).get(valor, valor)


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
        tipico = a.df[col].median()
        st.number_input(rotulo, min_value=int(minimo), max_value=int(maximo), value=None, step=1, key=col,
                        placeholder=f"ex.: {tipico:.0f}", help=f"Entre {minimo:.0f} e {maximo:.0f}." + (f" {ajuda}" if ajuda else ""))


def preencher_exemplo(a_colunas: list, valores: dict) -> None:
    """Callback dos botões: limpa o formulário e coloca os valores do exemplo."""
    for c in a_colunas:
        st.session_state[c] = valores.get(c)
    st.session_state["caso"] = dict(valores)


def limpar(a_colunas: list) -> None:
    for c in a_colunas:
        st.session_state[c] = None
    st.session_state.pop("caso", None)


def enviar(a_colunas: list) -> None:
    caso = {c: st.session_state[c] for c in a_colunas if st.session_state.get(c) is not None}
    if caso:
        st.session_state["caso"] = caso
    else:
        st.session_state.pop("caso", None)
        st.session_state["aviso_vazio"] = True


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


def tela_vazia() -> None:
    st.markdown(
        '<div class="vazio"><h3>Nenhum atendimento informado ainda</h3>'
        "<p>1. Escolha um exemplo ou preencha ao lado o que você sabe.<br>"
        "2. Clique em <b>Identificar perfil</b>.<br>"
        "3. Veja o perfil, a comparação e a reinternação histórica.</p>"
        "<p style='opacity:.7'>Não precisa preencher tudo: o que faltar é completado pelo atendimento mais parecido da base.</p></div>",
        unsafe_allow_html=True)


def mostrar_resultado(a: atr.Artefatos, resultado: pd.Series, informado: set) -> None:
    perfil = resultado["perfil"]
    cor = CORES[a.perfis.index(perfil) % len(CORES)]
    ref, base = a.referencia.loc[perfil], a.referencia.loc["Base inteira"]

    st.markdown(
        f'<div class="perfil" style="--cor:{cor}"><div class="nome">{perfil}</div>'
        f'<div class="sub">{ref["participacao"]:.1%} dos atendimentos da base · diagnóstico mais comum: {ref["diagnostico_principal"]}'.replace(".", ",") + "</div></div>",
        unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Atendimentos no perfil", f"{ref['atendimentos']:,.0f}".replace(",", "."))
    c2.metric("Idade mediana", f"{ref['idade_mediana']:.0f} anos")
    c3.metric("Internação (dias)", f"{ref['dias_internacao']:.0f}")
    st.progress(len(informado) / len(a.colunas),
                text=f"{len(informado)} de {len(a.colunas)} campos informados; o restante foi completado pelo atendimento mais parecido.")
    faixa_ressalva(a)

    aba_comp, aba_reint, aba_perfil, aba_dados = st.tabs(
        ["Comparação com o perfil", "Reinternação histórica", "Como é o perfil", "Dados usados"])

    with aba_comp:
        comp = pd.DataFrame({
            "Este caso": [resultado[c] for c in atr.UTILIZACAO],
            "Perfil": [ref[c] for c in atr.UTILIZACAO],
            "Base": [base[c] for c in atr.UTILIZACAO],
            "Valor": ["informado" if c in informado else "completado" for c in atr.UTILIZACAO],
        }, index=[ROTULOS[c][0] for c in atr.UTILIZACAO])
        st.dataframe(comp.style.format({"Este caso": "{:.0f}", "Perfil": "{:.0f}", "Base": "{:.0f}"}))
        st.caption("Perfil e Base mostram a mediana. Valor *completado* veio do atendimento mais parecido da base, e não do caso informado.")

    with aba_reint:
        st.caption("Como os atendimentos deste perfil terminaram, historicamente:")
        r1, r2, r3 = st.columns(3)
        for coluna, titulo, chave in [(r1, "Não reinternou (NO)", "reint_NO"), (r2, "Depois de 30 dias (>30)", "reint_>30"),
                                      (r3, "Em até 30 dias (<30)", "reint_<30")]:
            diferenca = (ref[chave] - base[chave]) * 100
            coluna.metric(titulo, f"{ref[chave]:.1%}".replace(".", ","),
                          f"{diferenca:+.1f} p.p. vs base".replace(".", ","), delta_color="off")
        reint = pd.DataFrame({
            "Base inteira": [base["reint_NO"], base["reint_>30"], base["reint_<30"]],
            "Neste perfil": [ref["reint_NO"], ref["reint_>30"], ref["reint_<30"]],
        }, index=["1 · NO", "2 · >30 dias", "3 · <30 dias"])
        st.bar_chart(reint, horizontal=True, stack=False, color=["#94A3B8", cor])
        st.info("Esta é a **frequência histórica do grupo**. Não é a probabilidade de reinternação deste paciente: "
                "a reinternação não participou da formação dos perfis e este projeto não é um modelo de risco.")

    with aba_perfil:
        t = a.tracos.loc[perfil]
        st.markdown(f"**Mais presente neste perfil que na base:** {humanizar(t['categorias_sobre_representadas'])}")
        st.markdown(f"**Medidas acima da média da base:** {humanizar(t['acima_da_base'])}")
        st.markdown(f"**Medidas abaixo da média da base:** {humanizar(t['abaixo_da_base'])}")
        st.caption("σ = desvios-padrão em relação à média da base inteira. Nas categorias, o primeiro número é a parte do perfil e o segundo a da base.")
        tabela = a.referencia[["atendimentos", "participacao", "idade_mediana", "dias_internacao", "qtd_medicamentos",
                               "qtd_internacoes_anteriores", "usou_insulina", "diagnostico_principal"]].rename(columns={
            "atendimentos": "Atendimentos", "participacao": "Participação", "idade_mediana": "Idade mediana",
            "dias_internacao": "Dias de internação", "qtd_medicamentos": "Medicamentos",
            "qtd_internacoes_anteriores": "Internações anteriores", "usou_insulina": "Usou insulina",
            "diagnostico_principal": "Diagnóstico mais comum"})
        st.markdown("**Todos os perfis** (medianas, exceto participação e insulina)")
        st.dataframe(tabela.style.format({"Atendimentos": "{:,.0f}", "Participação": "{:.1%}", "Idade mediana": "{:.0f}",
                                          "Dias de internação": "{:.0f}", "Medicamentos": "{:.0f}",
                                          "Internações anteriores": "{:.0f}", "Usou insulina": "{:.0%}"}))

    with aba_dados:
        dados = pd.DataFrame({
            "Valor": [str(valor_legivel(c, resultado[c])) for c in a.colunas],
            "Origem": ["informado" if c in informado else "completado" for c in a.colunas],
        }, index=[ROTULOS[c][0] for c in a.colunas])
        st.dataframe(dados, height=420)


def main() -> None:
    st.set_page_config(page_title="Perfis de atendimentos · diabetes", page_icon="🩺", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="hero"><h1>Perfis de atendimentos de pacientes com diabetes</h1>'
        "<p>Informe o que você sabe de um atendimento e veja de qual perfil ele mais se parece, "
        "como esse perfil é e como a reinternação se distribuiu nele.</p></div>", unsafe_allow_html=True)

    try:
        a = artefatos()
    except (FileNotFoundError, RuntimeError) as erro:
        st.error(f"Não consegui carregar o modelo: {erro}")
        st.stop()

    esquerda, direita = st.columns([5, 7], gap="large")

    with esquerda:
        st.subheader("Atendimento")
        st.caption("Comece por um exemplo ou preencha só o que souber.")
        botoes = st.columns(len(EXEMPLOS) + 1)
        for coluna, (nome, valores) in zip(botoes, EXEMPLOS.items()):
            coluna.button(nome, on_click=preencher_exemplo, args=(a.colunas, valores), width="stretch")
        botoes[-1].button("Limpar", on_click=limpar, args=(a.colunas,), width="stretch", type="tertiary")

        with st.form("atendimento", border=True):
            st.markdown("**O essencial**")
            for col in ESSENCIAIS:
                campo(a, col)
            for titulo, colunas in DETALHES:
                with st.expander(titulo):
                    for col in colunas:
                        campo(a, col)
            st.form_submit_button("Identificar perfil", type="primary", width="stretch", on_click=enviar, args=(a.colunas,))

    with direita:
        if st.session_state.pop("aviso_vazio", False):
            st.info("Preencha ao menos uma característica do atendimento.")
        caso = st.session_state.get("caso")
        if not caso:
            tela_vazia()
            return
        try:
            resultado = atr.classificar(a, caso)
        except ValueError as erro:
            st.error(str(erro))
            return
        mostrar_resultado(a, resultado, set(caso))


if __name__ == "__main__":
    main()
