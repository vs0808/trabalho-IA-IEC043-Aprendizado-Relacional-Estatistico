# ============================================================
# explainability.py
# Geração de explicações e regras probabilísticas
# ============================================================
#
# Este módulo transforma as probabilidades produzidas pelo
# modelo estatístico em saídas explicáveis no estilo ProbLog.
#
# Exemplo:
#   0.82 :: risco(joao) :- conectado_a(joao, daniel, 2).
#
# Essa saída combina:
# - probabilidade aprendida pelo modelo;
# - explicação lógica extraída da rede Prolog.
# ============================================================

import pandas as pd

from config import GRAU_SEM_CONEXAO


def gerar_regra_problog(linha: pd.Series) -> str:
    """
    Gera uma regra probabilística no estilo ProbLog para um cliente.

    Parâmetros:
        linha:
            Linha do DataFrame contendo:
            - cliente_id;
            - probabilidade_risco;
            - entidade_risco_mais_proxima;
            - grau_risco_rede.

    Retorna:
        Uma string no formato de regra ProbLog.
    """

    cliente = linha["cliente_id"]
    probabilidade = linha["probabilidade_risco"]
    entidade = linha["entidade_risco_mais_proxima"]
    grau = int(linha["grau_risco_rede"])

    if entidade == "sem_conexao" or grau == GRAU_SEM_CONEXAO:
        return (
            f"{probabilidade:.2f} :: risco({cliente}) "
            f":- sem_conexao_com_inadimplente_conhecido({cliente})."
        )

    return (
        f"{probabilidade:.2f} :: risco({cliente}) "
        f":- conectado_a({cliente}, {entidade}, {grau})."
    )


def gerar_explicacao_textual(linha: pd.Series) -> str:
    """
    Gera uma explicação em linguagem natural para a decisão do modelo.

    Essa função não substitui a regra lógica; ela apenas traduz
    a regra para uma forma mais compreensível para humanos.
    """

    cliente = linha["cliente_id"]
    renda = linha["renda_mensal"]
    score = linha["score_classico"]
    probabilidade = linha["probabilidade_risco"]
    grau = int(linha["grau_risco_rede"])
    entidade = linha["entidade_risco_mais_proxima"]
    intensidade = linha["intensidade_risco_rede"]

    percentual = probabilidade * 100

    if entidade == "sem_conexao" or grau == GRAU_SEM_CONEXAO:
        return (
            f"O cliente {cliente} possui renda mensal de R$ {renda:.2f}, "
            f"score clássico de {score} e não apresentou conexão conhecida "
            f"com entidades inadimplentes na base Prolog. "
            f"O modelo estimou risco de {percentual:.2f}%."
        )

    return (
        f"O cliente {cliente} possui renda mensal de R$ {renda:.2f}, "
        f"score clássico de {score} e está conectado à entidade inadimplente "
        f"{entidade} em grau {grau}. A intensidade relacional calculada foi "
        f"{intensidade:.3f}. Combinando atributos financeiros e relacionais, "
        f"o modelo estimou risco de {percentual:.2f}%."
    )


def adicionar_explicacoes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adiciona ao DataFrame:
    - uma regra estilo ProbLog;
    - uma explicação textual em linguagem natural.
    """

    df_explicado = df.copy()

    df_explicado["regra_problog"] = df_explicado.apply(
        gerar_regra_problog,
        axis=1
    )

    df_explicado["explicacao"] = df_explicado.apply(
        gerar_explicacao_textual,
        axis=1
    )

    return df_explicado