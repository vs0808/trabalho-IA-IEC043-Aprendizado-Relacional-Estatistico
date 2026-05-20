# ============================================================
# config.py
# Configurações centrais do projeto
# ============================================================
#
# Este arquivo concentra caminhos e constantes utilizadas
# nos demais módulos. Assim, se o nome de um arquivo mudar,
# a alteração é feita em apenas um lugar.
# ============================================================


# Nome do arquivo Prolog que contém a base relacional.
ARQUIVO_PROLOG = "rede_social.pl"


# Nome do arquivo CSV com os dados financeiros tradicionais.
ARQUIVO_DADOS = "dados_financeiros.csv"


# Nome da coluna que identifica cada cliente.
COLUNA_CLIENTE = "cliente_id"


# Nome da coluna alvo do problema de classificação.
COLUNA_ALVO = "inadimplente_historico"


# Colunas financeiras tradicionais usadas no modelo.
COLUNAS_TRADICIONAIS = [
    "renda_mensal",
    "score_classico"
]


# Colunas relacionais criadas a partir das consultas ao Prolog.
COLUNAS_RELACIONAIS = [
    "grau_risco_rede",
    "tem_risco_rede",
    "intensidade_risco_rede"
]


# Todas as features usadas no treinamento do classificador.
COLUNAS_MODELO = COLUNAS_TRADICIONAIS + COLUNAS_RELACIONAIS


# Valor usado quando o cliente não possui conexão conhecida
# com entidades inadimplentes.
#
# Usamos 99 em vez de 999 para evitar uma escala exagerada.
# Além disso, também criamos a coluna tem_risco_rede,
# então o modelo consegue distinguir ausência de conexão.
GRAU_SEM_CONEXAO = 99