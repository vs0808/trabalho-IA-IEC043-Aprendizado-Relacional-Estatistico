# Análise de Risco de Crédito Híbrido em Redes Sociais

Este projeto implementa um sistema didático de **Análise de Risco de Crédito Híbrido**, combinando duas abordagens de Inteligência Artificial:

1. **Raciocínio simbólico relacional**, usando **Prolog** para representar fatos, conexões sociais/financeiras e regras de propagação de risco.
2. **Aprendizado estatístico**, usando **Python**, **Pandas** e **Scikit-Learn** para transformar as inferências lógicas em atributos numéricos e treinar um classificador de risco.

A proposta segue o paradigma de **Statistical Relational Learning — SRL**, no qual regras lógicas são combinadas com pesos, probabilidades ou modelos estatísticos. Em vez de tratar uma regra como verdade absoluta, o sistema calcula uma probabilidade de risco a partir de atributos tradicionais e relacionais.

---

## Objetivo do projeto

O objetivo é construir um sistema capaz de avaliar risco de crédito considerando:

- características financeiras individuais do cliente;
- renda mensal;
- score clássico;
- histórico de inadimplência;
- conexões sociais ou financeiras com entidades inadimplentes;
- grau de proximidade na rede relacional;
- intensidade do risco relacional;
- probabilidade final estimada por Regressão Logística.

O resultado final não é apenas uma classificação numérica. O sistema também gera uma saída explicável no estilo **ProbLog**, como:

```prolog
0.82 :: risco(joao) :- conectado_a(joao, daniel, 2).
```

Essa regra indica que o cliente `joao` recebeu uma probabilidade de risco associada a uma explicação lógica: ele está conectado a `daniel`, uma entidade inadimplente, em determinado grau de proximidade.

---

## Ideia central

O projeto parte da limitação do raciocínio simbólico clássico.

Em uma regra Prolog tradicional, poderíamos ter algo como:

```prolog
risco(X) :- conectado_a_inadimplente(X, _).
```

Essa regra é determinística: se a condição for verdadeira, o risco é assumido como verdadeiro. Se for falsa, o risco é assumido como falso.

O problema é que, em dados reais, conexões sociais e financeiras não indicam certeza absoluta. Elas sugerem correlações, indícios e graus de influência.

Por isso, este projeto combina:

- **Prolog**, para representar e consultar a estrutura relacional;
- **Python**, para extrair atributos;
- **Scikit-Learn**, para aprender pesos estatísticos;
- **Regressão Logística**, para estimar probabilidades;
- **explicações XAI**, para tornar a decisão mais interpretável.

---

## Estrutura geral do projeto

A arquitetura proposta é modular:

```text
risco_credito_hibrido/
│
├── rede_social.pl
├── dados_financeiros.csv
├── requirements.txt
│
├── config.py
├── prolog_service.py
├── feature_engineering.py
├── model_training.py
├── explainability.py
└── main.py
```

---

## Responsabilidade de cada arquivo

| Arquivo | Responsabilidade |
|---|---|
| `rede_social.pl` | Define a base lógica Prolog: clientes, transações, inadimplentes e regras recursivas de conexão. |
| `dados_financeiros.csv` | Armazena os dados financeiros tradicionais dos clientes. |
| `requirements.txt` | Lista as dependências Python necessárias para executar o projeto. |
| `config.py` | Centraliza nomes de arquivos, colunas e constantes do projeto. |
| `prolog_service.py` | Faz a ponte entre Python e Prolog usando `pyswip`. |
| `feature_engineering.py` | Cria variáveis relacionais a partir das consultas feitas ao Prolog. |
| `model_training.py` | Treina o modelo de Regressão Logística e calcula probabilidades. |
| `explainability.py` | Gera regras estilo ProbLog e explicações textuais interpretáveis. |
| `main.py` | Orquestra todo o fluxo do projeto. |

---

## Fluxo conceitual

O funcionamento do sistema pode ser resumido assim:

```text
Base Prolog com fatos e regras
        ↓
Consulta lógica via pyswip
        ↓
Extração de grau de risco relacional
        ↓
Criação de features no Pandas
        ↓
Treinamento com Regressão Logística
        ↓
Cálculo de probabilidade de risco
        ↓
Geração de regra explicável estilo ProbLog
```

---

## Tecnologias utilizadas

- **Python 3**
- **SWI-Prolog**
- **pyswip**
- **Pandas**
- **Scikit-Learn**

---

## Saída esperada

Ao final da execução, o sistema gera:

- tabela com dados financeiros originais;
- tabela enriquecida com atributos relacionais;
- coeficientes aprendidos pela Regressão Logística;
- probabilidade de risco para cada cliente;
- regras probabilísticas estilo ProbLog;
- explicações textuais interpretáveis;
- arquivo `resultado_risco_credito.csv`.

Exemplo de regra gerada:

```prolog
0.76 :: risco(carlos) :- conectado_a(carlos, daniel, 1).
```

Interpretação:

> O cliente `carlos` recebeu uma probabilidade de risco de 76% porque, além de seus atributos financeiros, está diretamente conectado a `daniel`, uma entidade inadimplente conhecida.

---

## Relação com IA explicável

O projeto também tem uma finalidade de **XAI — Explainable Artificial Intelligence**.

A decisão do modelo não fica escondida em uma probabilidade isolada. Ela é acompanhada de uma explicação lógica baseada em relações explícitas da rede.

Assim, o sistema consegue responder:

- qual cliente foi avaliado;
- qual foi a probabilidade calculada;
- qual entidade inadimplente está próxima;
- qual é o grau de conexão;
- quais atributos financeiros foram considerados;
- qual regra lógica explica a previsão.

---

## Observação importante

Este projeto é didático e acadêmico. Ele não deve ser usado como sistema real de concessão de crédito sem validação estatística, auditoria, análise ética, controle de viés e revisão humana.

A conexão com uma pessoa inadimplente não deve ser interpretada como culpa ou prova de inadimplência. Ela é apenas uma variável relacional que pode ou não contribuir estatisticamente para a previsão.