% ============================================================
% rede_social.pl
% Base lógica relacional para análise de risco de crédito
% ============================================================
%
% Este arquivo representa a camada simbólica do projeto.
% Ele modela uma rede de transações entre clientes e permite
% calcular o grau de proximidade entre um cliente e entidades
% já conhecidas como inadimplentes.
%
% A ideia é que o Prolog responda perguntas como:
% - João está conectado a algum inadimplente?
% - Qual é o menor grau de conexão entre Ana e Daniel?
% - Qual entidade inadimplente está mais próxima de Carlos?
%
% O Python usará essas respostas para criar atributos numéricos
% que serão usados pela Regressão Logística.
% ============================================================


% ------------------------------------------------------------
% Fatos: clientes existentes na rede
% ------------------------------------------------------------
% Estes fatos não são obrigatórios para a recursão funcionar,
% mas ajudam a deixar a base mais organizada e explícita.

cliente(joao).
cliente(ana).
cliente(carlos).
cliente(daniel).
cliente(maria).
cliente(luiza).
cliente(fernando).
cliente(beatriz).
cliente(ricardo).
cliente(paulo).
cliente(julia).
cliente(marcos).


% ------------------------------------------------------------
% Fatos: transações entre clientes
% ------------------------------------------------------------
% transacao_entre(Origem, Destino, Valor).
%
% A transação representa uma relação financeira/social.
% No mundo real, ela poderia ser uma transferência, compra,
% empréstimo, vínculo comercial ou outro tipo de relação.
%
% Mesmo que a transação seja registrada em uma direção,
% para efeito de proximidade social/financeira trataremos
% a conexão como bidirecional na regra conexao_direta/3.

transacao_entre(joao, ana, 1500).
transacao_entre(ana, carlos, 800).
transacao_entre(carlos, daniel, 50).

transacao_entre(maria, ana, 600).
transacao_entre(luiza, maria, 300).
transacao_entre(beatriz, luiza, 250).

transacao_entre(ricardo, fernando, 1200).
transacao_entre(julia, ricardo, 400).
transacao_entre(marcos, julia, 350).

transacao_entre(paulo, marcos, 700).
transacao_entre(fernando, paulo, 200).


% ------------------------------------------------------------
% Fatos: inadimplentes conhecidos
% ------------------------------------------------------------
% inadimplente(Pessoa).
%
% Estes são clientes conhecidos como entidades de risco.
% A proximidade com eles não significa culpa automática,
% mas pode ser usada como indício estatístico no modelo.

inadimplente(daniel).
inadimplente(fernando).
inadimplente(paulo).


% ------------------------------------------------------------
% Regra: conexão direta
% ------------------------------------------------------------
% conexao_direta(X, Y, Valor).
%
% Esta regra considera uma transação como relação bidirecional.
% Ou seja:
% - se X transacionou com Y, então X está conectado a Y;
% - se Y transacionou com X, então X também está conectado a Y.
%
% Isso é útil porque, em redes sociais/financeiras, muitas vezes
% a existência do vínculo importa mais do que a direção da aresta.

conexao_direta(X, Y, Valor) :-
    transacao_entre(X, Y, Valor).

conexao_direta(X, Y, Valor) :-
    transacao_entre(Y, X, Valor).


% ------------------------------------------------------------
% Regra principal: conectado_a/3
% ------------------------------------------------------------
% conectado_a(X, Y, Grau).
%
% Esta regra calcula se X está conectado a Y e em qual grau.
%
% Exemplos esperados:
% conectado_a(carlos, daniel, 1).
% conectado_a(ana, daniel, 2).
% conectado_a(joao, daniel, 3).
%
% O terceiro argumento representa a distância na rede.
% Grau 1: conexão direta.
% Grau 2: conexão por um intermediário.
% Grau 3: conexão por dois intermediários.
%
% A lista [X] inicia o controle de nós visitados,
% evitando recursão infinita em redes com ciclos.

conectado_a(X, Y, Grau) :-
    caminho(X, Y, [X], Grau).


% ------------------------------------------------------------
% Caso base da recursão
% ------------------------------------------------------------
% Se existe conexão direta entre X e Y,
% então o grau de proximidade é 1.

caminho(X, Y, _Visitados, 1) :-
    conexao_direta(X, Y, _Valor).


% ------------------------------------------------------------
% Caso recursivo
% ------------------------------------------------------------
% X está conectado a Y se:
% - X está diretamente conectado a algum Z;
% - Z ainda não foi visitado;
% - Z está conectado a Y em algum GrauAnterior;
% - então o Grau atual é GrauAnterior + 1.
%
% A lista Visitados impede que o Prolog fique preso em ciclos,
% por exemplo: joao -> ana -> joao -> ana -> ...

caminho(X, Y, Visitados, Grau) :-
    conexao_direta(X, Z, _Valor),
    \+ member(Z, Visitados),
    caminho(Z, Y, [Z | Visitados], GrauAnterior),
    Grau is GrauAnterior + 1.


% ------------------------------------------------------------
% Regra: risco_conexao/3
% ------------------------------------------------------------
% risco_conexao(Cliente, EntidadeInadimplente, Grau).
%
% Esta regra identifica o grau de proximidade entre um cliente
% e uma entidade inadimplente conhecida.
%
% Se o próprio cliente já é inadimplente, o grau é 0.
% Isso é útil para o modelo entender que o risco histórico
% próprio é o caso mais forte possível.

risco_conexao(Cliente, Cliente, 0) :-
    inadimplente(Cliente).

risco_conexao(Cliente, EntidadeInadimplente, Grau) :-
    inadimplente(EntidadeInadimplente),
    Cliente \= EntidadeInadimplente,
    conectado_a(Cliente, EntidadeInadimplente, Grau).


% ------------------------------------------------------------
% Regra: grau_risco_minimo/3
% ------------------------------------------------------------
% grau_risco_minimo(Cliente, GrauMinimo, EntidadeMaisProxima).
%
% Um cliente pode estar conectado a mais de um inadimplente.
% Esta regra retorna a entidade inadimplente mais próxima
% e o menor grau de conexão encontrado.
%
% Exemplo:
% grau_risco_minimo(joao, Grau, Entidade).
%
% Pode retornar:
% Grau = 3
% Entidade = daniel

grau_risco_minimo(Cliente, GrauMinimo, EntidadeMaisProxima) :-
    setof(
        Grau-Entidade,
        risco_conexao(Cliente, Entidade, Grau),
        [GrauMinimo-EntidadeMaisProxima | _Outros]
    ).


% ------------------------------------------------------------
% Regra: possui_risco_relacional/1
% ------------------------------------------------------------
% possui_risco_relacional(Cliente).
%
% Retorna verdadeiro se o cliente possui algum caminho
% até uma entidade inadimplente.

possui_risco_relacional(Cliente) :-
    grau_risco_minimo(Cliente, _Grau, _Entidade).


% ------------------------------------------------------------
% Regra: intensidade_risco_relacional/2
% ------------------------------------------------------------
% intensidade_risco_relacional(Cliente, Intensidade).
%
% Converte o grau lógico em uma intensidade numérica simples.
%
% Fórmula:
% Intensidade = 1 / (Grau + 1)
%
% Interpretação:
% - Grau 0: intensidade 1.0
% - Grau 1: intensidade 0.5
% - Grau 2: intensidade 0.333...
% - Grau 3: intensidade 0.25
%
% Quanto mais distante o cliente está do inadimplente,
% menor a intensidade relacional do risco.

intensidade_risco_relacional(Cliente, Intensidade) :-
    grau_risco_minimo(Cliente, Grau, _Entidade),
    Intensidade is 1 / (Grau + 1).