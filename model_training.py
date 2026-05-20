# ============================================================
# model_training.py
# Treinamento do classificador estatístico de risco
# ============================================================
#
# Este módulo treina uma Regressão Logística usando:
# - atributos financeiros tradicionais;
# - atributos relacionais extraídos do Prolog.
#
# A Regressão Logística é adequada para o exercício porque:
# - gera probabilidades;
# - é relativamente interpretável;
# - permite analisar coeficientes;
# - combina bem com a ideia de saída probabilística.
# ============================================================

import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from config import COLUNAS_MODELO, COLUNA_ALVO


def treinar_modelo(df: pd.DataFrame) -> Pipeline:
    """
    Treina um modelo de Regressão Logística.

    Parâmetros:
        df:
            DataFrame já enriquecido com features relacionais.

    Retorna:
        Um Pipeline do Scikit-Learn contendo:
        - StandardScaler;
        - LogisticRegression.
    """

    X = df[COLUNAS_MODELO]
    y = df[COLUNA_ALVO]

    modelo = Pipeline(
        steps=[
            # Padroniza as variáveis para média 0 e desvio padrão 1.
            # Isso evita que renda_mensal domine o treinamento apenas
            # por estar em escala numérica maior.
            ("scaler", StandardScaler()),

            # Modelo estatístico de classificação binária.
            ("logistic_regression", LogisticRegression(random_state=42))
        ]
    )

    modelo.fit(X, y)

    return modelo


def prever_probabilidade_risco(
    modelo: Pipeline,
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calcula a probabilidade de inadimplência para cada cliente.

    Parâmetros:
        modelo:
            Pipeline já treinado.

        df:
            DataFrame com as colunas esperadas pelo modelo.

    Retorna:
        Uma cópia do DataFrame contendo a coluna probabilidade_risco.
    """

    df_resultado = df.copy()

    X = df_resultado[COLUNAS_MODELO]

    # predict_proba retorna duas colunas:
    # coluna 0: probabilidade da classe 0
    # coluna 1: probabilidade da classe 1
    #
    # Como classe 1 representa inadimplência,
    # usamos [:, 1].
    probabilidades = modelo.predict_proba(X)[:, 1]

    df_resultado["probabilidade_risco"] = probabilidades

    return df_resultado


def obter_coeficientes_modelo(modelo: Pipeline) -> pd.DataFrame:
    """
    Extrai os coeficientes aprendidos pela Regressão Logística.

    Retorna:
        DataFrame com o nome da feature e seu coeficiente.

    Interpretação:
        - coeficiente positivo: aumenta a chance de inadimplência;
        - coeficiente negativo: reduz a chance de inadimplência.
    """

    regressao = modelo.named_steps["logistic_regression"]

    coeficientes = regressao.coef_[0]

    df_coeficientes = pd.DataFrame(
        {
            "feature": COLUNAS_MODELO,
            "coeficiente": coeficientes
        }
    )

    return df_coeficientes.sort_values(
        by="coeficiente",
        ascending=False
    )