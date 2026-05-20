# ============================================================
# prolog_service.py
# Serviço de comunicação entre Python e Prolog
# ============================================================
#
# Este módulo concentra todas as consultas feitas ao arquivo
# rede_social.pl. Ele usa a biblioteca pyswip para consultar
# o motor SWI-Prolog.
#
# Responsabilidades:
# - carregar a base Prolog;
# - consultar grau mínimo de risco;
# - consultar entidade inadimplente mais próxima;
# - consultar intensidade relacional;
# - proteger o restante do código contra detalhes da sintaxe Prolog.
# ============================================================

from pyswip import Prolog

from config import ARQUIVO_PROLOG, GRAU_SEM_CONEXAO


class PrologService:
    """
    Classe responsável por encapsular a comunicação com o Prolog.

    Em vez de espalhar consultas como:
        prolog.query("grau_risco_minimo(joao, Grau, Entidade)")
    pelo projeto inteiro, centralizamos tudo aqui.

    Isso deixa o código mais organizado e facilita manutenção.
    """

    def __init__(self, caminho_base_prolog: str = ARQUIVO_PROLOG):
        """
        Inicializa o serviço Prolog e carrega a base lógica.

        Parâmetros:
            caminho_base_prolog:
                Caminho do arquivo .pl que contém fatos e regras.
        """

        self.prolog = Prolog()
        self.prolog.consult(caminho_base_prolog)

    @staticmethod
    def _normalizar_nome_cliente(nome: str) -> str:
        """
        Normaliza o nome do cliente para ser usado como átomo Prolog.

        No nosso dataset, os nomes já estão em minúsculas e sem espaço.
        Ainda assim, esta função garante uma padronização mínima.

        Exemplo:
            "Joao" -> "joao"
            " ana " -> "ana"
        """

        return str(nome).strip().lower()

    def obter_grau_risco_minimo(self, cliente: str) -> int:
        """
        Consulta no Prolog o menor grau de conexão do cliente
        com alguma entidade inadimplente.

        Retorna:
            - 0 se o próprio cliente é inadimplente conhecido;
            - 1 se está diretamente conectado a inadimplente;
            - 2, 3, ... se há conexões indiretas;
            - GRAU_SEM_CONEXAO se não houver conexão encontrada.
        """

        cliente = self._normalizar_nome_cliente(cliente)

        consulta = (
            f"grau_risco_minimo({cliente}, Grau, _Entidade)"
        )

        resultado = list(self.prolog.query(consulta))

        if not resultado:
            return GRAU_SEM_CONEXAO

        return int(resultado[0]["Grau"])

    def obter_entidade_risco_mais_proxima(self, cliente: str) -> str:
        """
        Consulta qual entidade inadimplente está mais próxima do cliente.

        Retorna:
            - nome da entidade inadimplente mais próxima;
            - "sem_conexao" se nenhuma conexão for encontrada.
        """

        cliente = self._normalizar_nome_cliente(cliente)

        consulta = (
            f"grau_risco_minimo({cliente}, _Grau, Entidade)"
        )

        resultado = list(self.prolog.query(consulta))

        if not resultado:
            return "sem_conexao"

        return str(resultado[0]["Entidade"])

    def obter_intensidade_risco_relacional(self, cliente: str) -> float:
        """
        Consulta a intensidade de risco relacional calculada no Prolog.

        A intensidade vem da regra:
            intensidade = 1 / (grau + 1)

        Se não houver conexão, retorna 0.0.
        """

        cliente = self._normalizar_nome_cliente(cliente)

        consulta = (
            f"intensidade_risco_relacional({cliente}, Intensidade)"
        )

        resultado = list(self.prolog.query(consulta))

        if not resultado:
            return 0.0

        return float(resultado[0]["Intensidade"])

    def possui_risco_relacional(self, cliente: str) -> int:
        """
        Verifica se o cliente possui algum caminho até entidade inadimplente.

        Retorna:
            1 se possui conexão relacional de risco;
            0 caso contrário.

        Usamos inteiro porque essa informação será uma feature numérica
        para o modelo de Machine Learning.
        """

        cliente = self._normalizar_nome_cliente(cliente)

        consulta = f"possui_risco_relacional({cliente})"

        resultado = list(self.prolog.query(consulta))

        return 1 if resultado else 0

    def explicar_conexao(self, cliente: str) -> dict:
        """
        Retorna um resumo interpretável da situação relacional do cliente.

        Essa função é útil para gerar explicações finais no estilo XAI.
        """

        grau = self.obter_grau_risco_minimo(cliente)
        entidade = self.obter_entidade_risco_mais_proxima(cliente)
        intensidade = self.obter_intensidade_risco_relacional(cliente)
        tem_risco = self.possui_risco_relacional(cliente)

        return {
            "cliente": self._normalizar_nome_cliente(cliente),
            "grau_risco_rede": grau,
            "entidade_risco_mais_proxima": entidade,
            "intensidade_risco_rede": intensidade,
            "tem_risco_rede": tem_risco
        }