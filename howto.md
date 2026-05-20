# HOWTO — Como rodar o projeto de Análise de Risco de Crédito Híbrido

Este guia mostra como preparar o ambiente e executar o projeto **Análise de Risco de Crédito Híbrido em Redes Sociais**, que combina **Prolog**, **Python**, **pyswip**, **Pandas** e **Scikit-Learn**.

O projeto usa o Prolog para representar relações sociais/financeiras e o Python para transformar essas relações em atributos numéricos, treinar uma Regressão Logística e gerar regras explicáveis no estilo ProbLog.

---

## 1. Estrutura esperada do projeto

Organize os arquivos em uma única pasta:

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

Todos os arquivos devem ficar no mesmo diretório para que os caminhos relativos funcionem corretamente.

---

## 2. Pré-requisitos

Antes de executar, instale:

- Python 3.9 ou superior;
- SWI-Prolog;
- pip;
- terminal, prompt de comando ou PowerShell.

Verifique o Python:

```bash
python --version
```

ou:

```bash
python3 --version
```

Verifique o Prolog:

```bash
swipl --version
```

Se ambos os comandos retornarem versões instaladas, o ambiente básico está pronto.

---

## 3. Instalando o SWI-Prolog

O `pyswip` depende do SWI-Prolog instalado no sistema.

### Windows

Baixe o instalador em:

```text
https://www.swi-prolog.org/download/stable
```

Instale normalmente, feche o terminal e abra novamente.

Teste:

```bash
swipl --version
```

### Linux Ubuntu/Debian

```bash
sudo apt update
sudo apt install swi-prolog
swipl --version
```

### macOS com Homebrew

```bash
brew install swi-prolog
swipl --version
```

---

## 4. Criando a pasta do projeto

No terminal:

```bash
mkdir risco_credito_hibrido
cd risco_credito_hibrido
```

Coloque dentro dela os arquivos do projeto:

```text
rede_social.pl
dados_financeiros.csv
requirements.txt
config.py
prolog_service.py
feature_engineering.py
model_training.py
explainability.py
main.py
```

---

## 5. Criando o ambiente virtual

Dentro da pasta do projeto, execute:

```bash
python -m venv venv
```

Se necessário:

```bash
python3 -m venv venv
```

---

## 6. Ativando o ambiente virtual

### Windows — Prompt de Comando

```bash
venv\Scripts\activate
```

### Windows — PowerShell

```bash
venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação:

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Depois tente novamente:

```bash
venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
source venv/bin/activate
```

Quando ativado, o terminal deve mostrar algo como:

```text
(venv)
```

---

## 7. Instalando as dependências

Com o ambiente virtual ativo, execute:

```bash
pip install -r requirements.txt
```

O arquivo `requirements.txt` deve conter:

```txt
pandas>=2.0.0
scikit-learn>=1.3.0
pyswip>=0.2.10
```

Para conferir:

```bash
pip list
```

---

## 8. Testando o Prolog separadamente

Antes de rodar o Python, teste a base lógica.

Na pasta do projeto:

```bash
swipl
```

Dentro do console Prolog:

```prolog
consult('rede_social.pl').
```

Saída esperada:

```prolog
true.
```

Agora teste uma conexão:

```prolog
conectado_a(joao, daniel, Grau).
```

Saída esperada:

```prolog
Grau = 3.
```

Isso significa que João está conectado a Daniel em três passos:

```text
joao -> ana -> carlos -> daniel
```

Teste o grau mínimo de risco:

```prolog
grau_risco_minimo(joao, Grau, Entidade).
```

Saída esperada:

```prolog
Grau = 3,
Entidade = daniel.
```

Teste Carlos:

```prolog
grau_risco_minimo(carlos, Grau, Entidade).
```

Saída esperada:

```prolog
Grau = 1,
Entidade = daniel.
```

Teste Daniel:

```prolog
grau_risco_minimo(daniel, Grau, Entidade).
```

Saída esperada:

```prolog
Grau = 0,
Entidade = daniel.
```

Para sair do Prolog:

```prolog
halt.
```

---

## 9. Rodando o projeto completo

Com o ambiente virtual ativo e dentro da pasta do projeto, execute:

```bash
python main.py
```

ou:

```bash
python3 main.py
```

---

## 10. O que o programa faz ao rodar

O arquivo `main.py` executa o fluxo completo:

```text
1. Carrega dados_financeiros.csv
2. Carrega rede_social.pl
3. Consulta o Prolog usando pyswip
4. Cria atributos relacionais no DataFrame
5. Treina uma Regressão Logística
6. Calcula probabilidades de risco
7. Gera regras estilo ProbLog
8. Gera explicações textuais
9. Salva resultado_risco_credito.csv
```

---

## 11. Dados originais

O programa primeiro exibe os dados financeiros tradicionais:

```text
cliente_id  renda_mensal  score_classico  inadimplente_historico
joao        5200          750             0
ana         3100          610             0
carlos      1800          420             1
daniel      1200          350             1
...
```

Essas colunas significam:

| Coluna | Significado |
|---|---|
| `cliente_id` | Identificador do cliente. |
| `renda_mensal` | Renda mensal informada. |
| `score_classico` | Score financeiro tradicional. |
| `inadimplente_historico` | Alvo do modelo: 0 para adimplente e 1 para inadimplente. |

---

## 12. Dados enriquecidos pelo Prolog

Depois, o sistema adiciona colunas relacionais:

```text
cliente_id  grau_risco_rede  tem_risco_rede  intensidade_risco_rede  entidade_risco_mais_proxima
joao        3                1               0.250000                 daniel
ana         2                1               0.333333                 daniel
carlos      1                1               0.500000                 daniel
daniel      0                1               1.000000                 daniel
```

Significado:

| Coluna | Significado |
|---|---|
| `grau_risco_rede` | Menor distância até um inadimplente conhecido. |
| `tem_risco_rede` | 1 se há conexão com inadimplente; 0 se não há. |
| `intensidade_risco_rede` | Intensidade calculada por `1 / (grau + 1)`. |
| `entidade_risco_mais_proxima` | Inadimplente mais próximo na rede. |

---

## 13. Interpretação do grau de risco

O grau indica proximidade com uma entidade inadimplente:

```text
0 = o próprio cliente é inadimplente conhecido
1 = conexão direta com inadimplente
2 = conexão por um intermediário
3 = conexão por dois intermediários
99 = sem conexão conhecida
```

Quanto menor o grau, maior a proximidade relacional com o risco.

---

## 14. Interpretação da intensidade

A intensidade relacional é calculada assim:

```text
intensidade = 1 / (grau + 1)
```

Exemplos:

```text
grau 0 -> intensidade 1.000
grau 1 -> intensidade 0.500
grau 2 -> intensidade 0.333
grau 3 -> intensidade 0.250
sem conexão -> intensidade 0.000
```

---

## 15. Treinamento do modelo

O modelo usa as seguintes variáveis:

```text
renda_mensal
score_classico
grau_risco_rede
tem_risco_rede
intensidade_risco_rede
```

O alvo é:

```text
inadimplente_historico
```

O algoritmo utilizado é:

```text
Regressão Logística
```

A Regressão Logística é adequada porque gera probabilidades e seus coeficientes são interpretáveis.

---

## 16. Coeficientes aprendidos

O programa mostra uma tabela parecida com:

```text
feature                    coeficiente
intensidade_risco_rede      0.82
tem_risco_rede              0.31
grau_risco_rede            -0.28
renda_mensal               -0.65
score_classico             -0.91
```

Interpretação:

```text
coeficiente positivo -> aumenta a chance de inadimplência
coeficiente negativo -> reduz a chance de inadimplência
```

Exemplos:

- score maior tende a reduzir risco;
- renda maior tende a reduzir risco;
- maior intensidade relacional tende a aumentar risco;
- grau maior indica distância maior do inadimplente, então tende a reduzir risco.

---

## 17. Probabilidades de risco

O modelo calcula uma probabilidade para cada cliente:

```text
cliente_id  probabilidade_risco
joao        0.18
ana         0.32
carlos      0.76
daniel      0.91
```

Interpretação:

```text
0.18 = 18% de risco estimado
0.32 = 32% de risco estimado
0.76 = 76% de risco estimado
0.91 = 91% de risco estimado
```

Os valores reais podem variar conforme os dados.

---

## 18. Regras estilo ProbLog

O sistema gera saídas como:

```prolog
0.18 :: risco(joao) :- conectado_a(joao, daniel, 3).
0.32 :: risco(ana) :- conectado_a(ana, daniel, 2).
0.76 :: risco(carlos) :- conectado_a(carlos, daniel, 1).
0.91 :: risco(daniel) :- conectado_a(daniel, daniel, 0).
```

Essas regras combinam:

- probabilidade calculada pela Regressão Logística;
- relação lógica inferida pelo Prolog;
- entidade inadimplente mais próxima;
- grau de conexão na rede.

Exemplo:

```prolog
0.76 :: risco(carlos) :- conectado_a(carlos, daniel, 1).
```

Significa:

> O modelo estimou 76% de risco para Carlos, considerando seus atributos financeiros e sua conexão direta com Daniel, uma entidade inadimplente conhecida.

---

## 19. Explicações textuais

Além das regras, o sistema gera explicações em linguagem natural:

```text
O cliente carlos possui renda mensal de R$ 1800.00, score clássico de 420 e está conectado à entidade inadimplente daniel em grau 1. A intensidade relacional calculada foi 0.500. Combinando atributos financeiros e relacionais, o modelo estimou risco de 76.00%.
```

Essas explicações ajudam na parte de IA Explicável, ou XAI.

---

## 20. Arquivo gerado ao final

Ao terminar, o programa salva:

```text
resultado_risco_credito.csv
```

Esse arquivo contém:

```text
cliente_id
renda_mensal
score_classico
inadimplente_historico
grau_risco_rede
tem_risco_rede
intensidade_risco_rede
entidade_risco_mais_proxima
probabilidade_risco
regra_problog
explicacao
```

Você pode abrir esse arquivo no Excel, LibreOffice, Google Sheets ou Pandas.

---

## 21. Como abrir o resultado no Python

```python
import pandas as pd

df = pd.read_csv("resultado_risco_credito.csv")
print(df)
```

---

## 22. Problemas comuns

### Erro: `No module named pyswip`

Solução:

```bash
pip install -r requirements.txt
```

ou:

```bash
pip install pyswip
```

Confirme também se o ambiente virtual está ativo.

---

### Erro: SWI-Prolog não encontrado

Teste:

```bash
swipl --version
```

Se não funcionar, instale ou reinstale o SWI-Prolog.

No Windows, feche e abra o terminal após instalar.

---

### Erro: `rede_social.pl` não encontrado

Confirme se `rede_social.pl` está na mesma pasta de `main.py`.

A estrutura precisa estar assim:

```text
risco_credito_hibrido/
├── main.py
├── rede_social.pl
└── ...
```

Rode o comando dentro da pasta correta:

```bash
cd risco_credito_hibrido
python main.py
```

---

### Erro de nomes no Prolog

No Prolog, nomes com letra maiúscula são variáveis.

Use:

```prolog
joao
ana
daniel
```

Não use:

```prolog
Joao
Ana
Daniel
```

Por isso, no CSV, mantenha os nomes em minúsculas.

---

## 23. Checklist rápido

Antes de executar, confirme:

```text
[ ] Python instalado
[ ] SWI-Prolog instalado
[ ] Ambiente virtual criado
[ ] Ambiente virtual ativado
[ ] Dependências instaladas
[ ] Todos os arquivos estão na mesma pasta
[ ] rede_social.pl foi testado no swipl
[ ] main.py foi executado
[ ] resultado_risco_credito.csv foi gerado
```

---

## 24. Comando final de execução

O comando principal é:

```bash
python main.py
```

ou:

```bash
python3 main.py
```

Se o sistema gerar regras ProbLog e criar `resultado_risco_credito.csv`, o projeto rodou corretamente.

---

## 25. Observação final

Este projeto é acadêmico e demonstrativo. Ele mostra como combinar lógica relacional e aprendizado estatístico para produzir uma saída mais explicável.

A conexão com uma entidade inadimplente não deve ser interpretada como culpa ou prova definitiva de risco. Ela é apenas uma variável relacional usada pelo modelo estatístico.