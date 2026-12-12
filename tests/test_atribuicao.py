"""Testes da atribuição de perfis. Pulados se o 04.0 ainda não gerou o modelo."""

import pytest

from src.deployment import atribuicao as atr

pytestmark = pytest.mark.skipif(
    not (atr.PASTA_MODELOS / "selecionado.json").exists() or not (atr.PASTA_DADOS / "perfis.csv").exists(),
    reason="rode os notebooks 02, 03 e 04.0 antes",
)


@pytest.fixture(scope="module")
def a():
    return atr.carregar()


def test_atendimento_valido_recebe_um_perfil(a):
    r = atr.classificar(a, {"faixa_etaria": "[70-80)", "tipo_admissao": "Emergência", "dias_internacao": 9})
    assert r["perfil"] in a.perfis


def test_combinacao_inexistente_na_base_nao_trava(a):
    # nenhuma criança de [0-10) tem diagnóstico principal de neoplasias na base
    assert not ((a.df["faixa_etaria"] == "[0-10)") & (a.df["grupo_diagnostico_principal"] == "Neoplasias")).any()
    r = atr.classificar(a, {"faixa_etaria": "[0-10)", "grupo_diagnostico_principal": "Neoplasias"})
    assert r["perfil"] in a.perfis
    assert r["faixa_etaria"] == "[0-10)" and r["grupo_diagnostico_principal"] == "Neoplasias"  # o informado vale mais
    assert len(r.attrs["diferencas"]) == 1  # o mais parecido repete uma das duas categorias


def test_categoria_inexistente_e_barrada(a):
    with pytest.raises(ValueError, match="não existe"):
        atr.classificar(a, {"faixa_etaria": "[150-160)"})


def test_valor_fora_da_faixa_e_barrado(a):
    with pytest.raises(ValueError, match="fora da faixa"):
        atr.classificar(a, {"dias_internacao": 40})


def test_combinacao_impossivel_e_barrada(a):
    with pytest.raises(ValueError, match="impossível"):
        atr.classificar(a, {"qtd_medicamentos_diabetes": 0, "usou_insulina": 1})


def test_atendimentos_da_base_voltam_ao_proprio_perfil(a):
    amostra = a.df.sample(200, random_state=0)
    for _, linha in amostra.iterrows():
        caso = {c: (linha[c].item() if hasattr(linha[c], "item") else linha[c]) for c in a.colunas}
        assert atr.classificar(a, caso)["perfil"] == linha["perfil"]
