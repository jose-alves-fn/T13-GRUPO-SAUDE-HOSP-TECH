"""Atribuição de um atendimento novo a um perfil.

É a mesma lógica do notebook 06-implantacao, em módulo, para a aplicação Streamlit reaproveitar.
Nada é treinado aqui: tudo vem dos arquivos salvos pelos notebooks 02, 03 e 04.0.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
PASTA_DADOS = RAIZ / "data" / "processed"
PASTA_MODELOS = RAIZ / "models"
PASTA_RELATORIOS = RAIZ / "reports"

try:  # o .joblib guarda KMedianas/KMedoides por referência, se um deles for o vencedor
    from src.model.modelos_cluster import KMedianas, KMedoides  # noqa: F401
except ImportError:  # o Birch, por exemplo, não depende deles
    pass

UTILIZACAO = {  # indicadores de utilização que a aplicação mostra
    "dias_internacao": "Dias de internação",
    "qtd_procedimentos_laboratoriais": "Procedimentos laboratoriais",
    "qtd_procedimentos": "Procedimentos",
    "qtd_medicamentos": "Medicamentos administrados",
    "qtd_internacoes_anteriores": "Internações no ano anterior",
    "qtd_atendimentos_emergenciais": "Atendimentos de emergência no ano anterior",
    "qtd_atendimentos_ambulatoriais": "Atendimentos ambulatoriais no ano anterior",
}


@dataclass
class Artefatos:
    """Tudo o que a aplicação precisa, carregado uma vez."""

    modelo: object
    preprocessador: object
    selecionado: dict
    colunas: list
    numericas: list
    binarias: list
    categorias: dict  # coluna -> valores válidos (ordinais na ordem da escala)
    limites: dict  # coluna numérica -> [mínimo, máximo] observados na base
    df: pd.DataFrame  # base tratada, com a coluna "perfil"
    nomes: dict  # id do algoritmo -> "Perfil A"...
    perfis: list
    referencia: pd.DataFrame  # valores típicos de cada perfil e da base inteira
    tracos: pd.DataFrame  # o que mais distingue cada perfil
    amplitude: pd.Series
    tipicos: dict  # mediana de cada numérica, usada como exemplo nos campos
    avaliacao: dict | None  # decisão do notebook 05, se existir


def idade_aprox(d: pd.DataFrame) -> pd.Series:
    """Ponto médio da faixa etária: '[70-80)' -> 75."""
    pontos = {f: int(f[1:].split("-")[0]) + 5 for f in d["faixa_etaria"].unique()}  # só 10 faixas: mapear é bem mais rápido que regex linha a linha
    return d["faixa_etaria"].map(pontos)


def _resumo(d: pd.DataFrame, total: int) -> pd.Series:
    linha = {"atendimentos": len(d), "participacao": len(d) / total, "idade_mediana": idade_aprox(d).median()}
    linha.update({c: d[c].median() for c in UTILIZACAO})
    linha["usou_insulina"] = d["usou_insulina"].mean()
    linha["alterou_medicacao"] = d["alterou_medicacao"].mean()
    linha["diagnostico_principal"] = d["grupo_diagnostico_principal"].mode().iloc[0]
    for chave, col in [("origem", "origem_admissao"), ("tipo", "tipo_admissao")]:
        partes = d[col].value_counts(normalize=True)
        linha[f"{chave}_mais_comum"], linha[f"{chave}_parte"] = partes.index[0], partes.iloc[0]
    reint = d["situacao_reinternacao"].value_counts(normalize=True)
    linha.update({f"reint_{k}": reint.get(k, 0.0) for k in ["NO", ">30", "<30"]})
    return pd.Series(linha)


def _tracos(d, perfis, numericas, categoricas, topo=3, parte_minima=0.10, lift_minimo=1.3, z_minimo=0.2):
    """O que mais distingue cada perfil da base: numéricas em desvios-padrão, categorias em lift."""
    num = pd.concat([d[numericas], idade_aprox(d).rename("idade_aprox")], axis=1)
    z = (num.groupby(d["perfil"]).mean() - num.mean()) / num.std()
    parte_base = {c: d[c].value_counts(normalize=True) for c in categoricas}
    saida = {}
    for p in perfis:
        zp = z.loc[p].sort_values()
        altas = [f"{c} ({v:+.1f}σ)" for c, v in zp[::-1].head(topo).items() if v > z_minimo]
        baixas = [f"{c} ({v:+.1f}σ)" for c, v in zp.head(topo).items() if v < -z_minimo]
        sobre = []
        for c in categoricas:
            for valor, parte in d.loc[d["perfil"] == p, c].value_counts(normalize=True).items():
                lift = parte / parte_base[c][valor]
                if parte >= parte_minima and lift >= lift_minimo:
                    sobre.append((lift, f"{c}={valor} ({parte:.0%} vs {parte_base[c][valor]:.0%})"))
        saida[p] = {
            "acima_da_base": "; ".join(altas) or "—",
            "abaixo_da_base": "; ".join(baixas) or "—",
            "categorias_sobre_representadas": "; ".join(t for _, t in sorted(sobre, reverse=True)[:topo]) or "—",
        }
    return pd.DataFrame(saida).T


def carregar() -> Artefatos:
    """Lê os arquivos dos notebooks e confere que eles ainda batem entre si."""
    selecionado = json.loads((PASTA_MODELOS / "selecionado.json").read_text(encoding="utf-8"))
    modelo = joblib.load(PASTA_MODELOS / selecionado["arquivo"])
    preprocessador = joblib.load(PASTA_MODELOS / "preprocessador.joblib")
    atributos = json.loads((PASTA_MODELOS / "atributos_modelo.json").read_text(encoding="utf-8"))

    df = pd.read_csv(PASTA_DADOS / "diabetes_atendimentos_tratado.csv", sep=";")
    perfis_csv = pd.read_csv(PASTA_DADOS / "perfis.csv", sep=";")

    colunas = atributos["colunas_entrada"]
    numericas = atributos["numericas"] + atributos["binarias"]
    categorias = {**atributos["ordinais"], **atributos["nominais"]}
    if not hasattr(modelo, "predict"):
        raise RuntimeError("Este modelo não classifica atendimento novo (ward e dbscan não têm predict).")
    if not (perfis_csv["id_atendimento"].to_numpy() == df["id_atendimento"].to_numpy()).all():
        raise RuntimeError("perfis.csv não corresponde à base tratada: rode o notebook 04.0 de novo.")

    rotulos = perfis_csv["perfil"].to_numpy()
    X_conferencia = preprocessador.transform(df[colunas].head(5000)).to_numpy()  # confere só uma amostra: a base inteira atrasaria a abertura
    if not (modelo.predict(X_conferencia) == rotulos[:5000]).all():
        raise RuntimeError("O modelo salvo não reproduz o perfis.csv: rode o notebook 04.0 de novo.")

    nomes = {int(p): n for p, n in selecionado["nomes_perfis"].items()}
    df["perfil"] = pd.Series(rotulos).map(nomes)
    perfis = list(nomes.values())

    referencia = pd.DataFrame({p: _resumo(df[df["perfil"] == p], len(df)) for p in perfis}).T
    referencia.loc["Base inteira"] = _resumo(df, len(df))
    categoricas = [c for c in categorias if c != "faixa_etaria"]
    tracos = _tracos(df, perfis, numericas, categoricas)

    caminho = PASTA_RELATORIOS / "05-avaliacao.json"
    avaliacao = json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else None

    return Artefatos(
        modelo=modelo, preprocessador=preprocessador, selecionado=selecionado, colunas=colunas,
        numericas=numericas, binarias=atributos["binarias"], categorias=categorias,
        limites=atributos["limites_numericos"], df=df, nomes=nomes, perfis=perfis,
        referencia=referencia, tracos=tracos,
        amplitude=(df[numericas].max() - df[numericas].min()).replace(0, 1),
        tipicos=df[numericas].median().to_dict(), avaliacao=avaliacao,
    )


def validar(a: Artefatos, caso: dict) -> None:
    """Barra entrada impossível, dizendo o que é válido."""
    desconhecidas = set(caso) - set(a.colunas)
    if desconhecidas:
        raise ValueError(f"Colunas que não existem: {sorted(desconhecidas)}")
    for col, valor in caso.items():
        if col in a.categorias:
            if valor not in a.categorias[col]:
                raise ValueError(f'{col}: "{valor}" não existe. Válidos: {a.categorias[col]}')
        else:
            if float(valor) != int(valor):
                raise ValueError(f"{col}: {valor} não é inteiro (as numéricas são contagens ou 0/1)")
            if col in a.limites and not a.limites[col][0] <= valor <= a.limites[col][1]:
                raise ValueError(f"{col}: {valor} fora da faixa da base {a.limites[col]}")
            if col in a.binarias and valor not in (0, 1):
                raise ValueError(f"{col}: precisa ser 0 ou 1")


def validar_coerencia(linha: dict) -> None:
    """Regras que valem em 100% dos atendimentos da base."""
    regras = [
        (linha["usou_insulina"] + linha["usou_metformina"] <= linha["qtd_medicamentos_diabetes"],
         "insulina + metformina não pode passar de qtd_medicamentos_diabetes"),
        (linha["qtd_medicamentos_diabetes"] > 0 or linha["alterou_medicacao"] == 0,
         "sem medicamento para diabetes não há alteração de medicação"),
        (linha["qtd_medicamentos"] >= linha["qtd_medicamentos_diabetes"],
         "qtd_medicamentos não pode ser menor que qtd_medicamentos_diabetes"),
        (linha["qtd_grupos_diagnostico"] <= linha["qtd_diagnosticos"],
         "qtd_grupos_diagnostico não pode passar de qtd_diagnosticos"),
    ]
    for ok, mensagem in regras:
        if not ok:
            raise ValueError(f"Combinação impossível: {mensagem}")


def mais_parecido(a: Artefatos, caso: dict) -> tuple[pd.Series, list]:
    """Atendimento da base mais parecido com o caso.

    Primeiro vale quem repete mais categorias informadas (se existir combinação exata, só ela concorre);
    entre os empatados, vale quem tem os números mais próximos. Devolve também as categorias em que o
    escolhido difere do que foi informado (vazio quando a combinação existe na base).
    """
    candidatos = a.df[a.colunas]
    informadas_cat = [c for c in caso if c in a.categorias]
    if informadas_cat:
        divergencias = sum((candidatos[c] != caso[c]).astype(int) for c in informadas_cat)
        candidatos = candidatos[divergencias == divergencias.min()]
    informadas = [c for c in caso if c in a.numericas]
    if informadas:
        referencia_num, cols = pd.Series(caso)[informadas].astype(float), informadas
    else:
        referencia_num, cols = candidatos[a.numericas].median(), a.numericas  # o mais central dos candidatos
    distancia = ((candidatos[cols] - referencia_num).abs() / a.amplitude[cols]).sum(axis=1)
    escolhido = candidatos.loc[distancia.idxmin()]
    return escolhido, [c for c in informadas_cat if escolhido[c] != caso[c]]


def classificar(a: Artefatos, caso: dict) -> pd.Series:
    """Completa o caso pelo atendimento mais parecido e devolve a linha completa com o perfil.

    `resultado.attrs["diferencas"]` lista as categorias informadas que nenhum atendimento da base repete junto com as outras.
    """
    validar(a, caso)
    escolhido, diferencas = mais_parecido(a, caso)
    linha = {**escolhido.to_dict(), **caso}  # o que o usuário informou vale mais que o completado
    validar_coerencia(linha)
    entrada = pd.DataFrame([linha])[a.colunas].astype(a.df[a.colunas].dtypes.to_dict())
    X_novo = a.preprocessador.transform(entrada).to_numpy()
    perfil = a.nomes[int(a.modelo.predict(X_novo)[0])]
    resultado = pd.concat([entrada.iloc[0], pd.Series({"perfil": perfil})])
    resultado.attrs["diferencas"] = diferencas
    return resultado
