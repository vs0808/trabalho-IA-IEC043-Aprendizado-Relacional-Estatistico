# ============================================================
# feature_engineering.py
# Criação de atributos relacionais com apoio do Prolog
# ============================================================
#
# Este módulo enriquece o dataset financeiro tradicional
# com variáveis lógicas/relacionais extraídas da base Prolog.
#
# Antes:
#   cliente_id, renda_mensal, score_classico, inadimplente_historico
#
# Depois:
#   cliente_id, renda_mensal, score_classico, inadimplente_historico,
#   grau_risco_rede, tem_risco_rede, intensidade_risco_rede,
#   entidade_risco_mais_proxima
# ============================================================

import pandas as pd

from config import COLUNA_CLIENTE
from prolog_service import PrologService


def adicionar_features_relacionais(
    df: pd.DataFrame,
    prolog_service: PrologService
) -> pd.DataFrame:
    """
    Adiciona ao DataFrame as features relacionais calculadas pelo Prolog.

    Parâmetros:
        df:
            DataFrame com dados financeiros tradicionais.

        prolog_service:
            Instância da classe PrologService, responsável por consultar
            a base lógica.

    Retorna:
        Um novo DataFrame enriquecido com variáveis relacionais.
    """

    # Criamos uma cópia para evitar alterar o DataFrame original diretamente.
    df_enriquecido = df.copy()

    # Grau mínimo de conexão com alguma entidade inadimplente.
    # Quanto menor o grau, mais próximo o cliente está de um risco conhecido.
    df_enriquecido["grau_risco_rede"] = df_enriquecido[COLUNA_CLIENTE].apply(
        prolog_service.obter_grau_risco_minimo
    )

    # Variável binária:
    # 1 = possui conexão com inadimplente conhecido;
    # 0 = não possui conexão conhecida.
    df_enriquecido["tem_risco_rede"] = df_enriquecido[COLUNA_CLIENTE].apply(
        prolog_service.possui_risco_relacional
    )

    # Intensidade calculada no Prolog.
    # Quanto mais próximo do inadimplente, maior a intensidade.
    df_enriquecido["intensidade_risco_rede"] = df_enriquecido[COLUNA_CLIENTE].apply(
        prolog_service.obter_intensidade_risco_relacional
    )

    # Esta coluna não será usada diretamente no treinamento,
    # porque é textual, mas será usada na explicação final.
    df_enriquecido["entidade_risco_mais_proxima"] = df_enriquecido[COLUNA_CLIENTE].apply(
        prolog_service.obter_entidade_risco_mais_proxima
    )

    return df_enriquecido