# -*- coding: utf-8 -*-
"""
O contrato da trilha: as 6 etapas, e o que cada folha de resposta
(respostas/etapaN.txt) tem que trazer.

Cada campo tem um TIPO, que diz como a conferencia o avalia:

  preenchido   basta ter uma resposta (uma decisao escrita; so reprova vazia)
  escolha      tem que ser uma das opcoes, e a opcao certa
  numero       um numero perto do valor de referencia (o que o notebook mostra)
  numero_maior um numero ESTRITAMENTE maior que um valor de referencia
  lista         um conjunto (separado por virgula) igual ao de referencia

Os valores de referencia (numeros e listas) vem de liga/calc.py, calculados
dos dados. O make gabarito escreve, em cada folha, uma resposta que passa.
"""

ETAPAS = [
    {
        "num": 1, "nome": "Do pedido à pergunta", "curto": "do pedido à pergunta",
        "pasta": "trilha/01_do_pedido_a_pergunta",
        "campos": [
            {"chave": "pergunta", "rotulo": "a pergunta respondível", "kind": "escolha",
             "opcoes": ["ia_para_vender_mais", "recompra_30d", "satisfacao_geral"],
             "correta": "recompra_30d",
             "porque": "'ia_para_vender_mais' não é uma pergunta que os dados respondem; "
                       "'satisfacao_geral' não tem alvo nos dados. A respondível é recompra_30d."},
            {"chave": "indicador", "rotulo": "o indicador mensurável", "kind": "escolha",
             "opcoes": ["uma_ia_boa", "taxa_recompra_30d", "mais_vendas"],
             "correta": "taxa_recompra_30d",
             "porque": "indicador mensurável é um número que dá para medir: a taxa de recompra em 30 dias."},
            {"chave": "prazo_dias", "rotulo": "o prazo da previsão, em dias", "kind": "numero",
             "ref": "prazo_dias", "tol": 0,
             "porque": "a ficha precisa de um prazo: a janela da previsão é de 30 dias."},
            {"chave": "decisao", "rotulo": "a decisão que a previsão apoia", "kind": "preenchido",
             "gabarito": "a quem oferecer um cupom de recompra"},
            {"chave": "publico", "rotulo": "quem usa a decisão", "kind": "preenchido",
             "gabarito": "o time de CRM, que dispara o cupom"},
        ],
    },
    {
        "num": 2, "nome": "Os dados e as variáveis", "curto": "dados e variáveis",
        "pasta": "trilha/02_dados_e_variaveis",
        "campos": [
            {"chave": "do_futuro", "rotulo": "as variáveis que vêm do futuro", "kind": "lista",
             "ref": "do_futuro",
             "porque": "na hora da compra ainda não se sabe se o cliente vai voltar (comprou_de_novo_30d), "
                       "se vai devolver (devolvido) nem a nota (avaliacao)."},
            {"chave": "alvo", "rotulo": "qual coluna é o alvo (o que se quer prever)", "kind": "escolha",
             "opcoes": ["valor", "comprou_de_novo_30d", "segmento"],
             "correta": "comprou_de_novo_30d",
             "porque": "o alvo é o que a previsão tenta acertar: comprou_de_novo_30d."},
        ],
    },
    {
        "num": 3, "nome": "A régua: baseline e critério", "curto": "a régua",
        "pasta": "trilha/03_a_regua",
        "campos": [
            {"chave": "periodo_baseline", "rotulo": "em que período medir o baseline", "kind": "escolha",
             "opcoes": ["todos_os_pedidos", "so_os_maduros"],
             "correta": "so_os_maduros",
             "porque": "os pedidos dos últimos 30 dias ainda não têm como saber a recompra: "
                       "contam como 'não' sem ser. O baseline honesto usa só os pedidos maduros."},
            {"chave": "baseline_pct", "rotulo": "a acurácia do baseline (%)", "kind": "numero",
             "ref": "baseline_pct", "tol": 0.5,
             "porque": "o baseline é 'chutar sempre a classe mais comum', medido nos pedidos maduros."},
            {"chave": "criterio_sucesso_pct", "rotulo": "o critério de sucesso (%)", "kind": "numero_maior",
             "que_ref": "baseline_pct",
             "porque": "o critério de sucesso só vale se for MAIOR que o baseline: um modelo tem "
                       "que bater quem não usa modelo nenhum."},
        ],
    },
    {
        "num": 4, "nome": "Treino, validação e teste", "curto": "treino/teste",
        "pasta": "trilha/04_treino_validacao_teste",
        "campos": [
            {"chave": "divisao", "rotulo": "como dividir treino e teste", "kind": "escolha",
             "opcoes": ["aleatoria", "temporal"],
             "correta": "temporal",
             "porque": "em produção só se conhece o passado: treina-se com os meses antigos e "
                       "testa-se nos recentes. Sortear linhas deixa o mesmo cliente nos dois lados."},
            {"chave": "clientes_vazados_aleatoria", "rotulo": "clientes nos dois lados na divisão aleatória",
             "kind": "numero", "ref": "clientes_vazados_aleatoria", "tol": 0,
             "porque": "o notebook mostra quantos clientes aparecem ao mesmo tempo no treino e no teste "
                       "quando a divisão é por sorteio."},
            {"chave": "vaza_no_teste_temporal", "rotulo": "a divisão temporal deixa data do futuro no treino?",
             "kind": "escolha", "opcoes": ["sim", "nao"], "correta": "nao",
             "porque": "na divisão por tempo, o treino fica todo antes do corte e o teste todo depois: "
                       "nenhuma data do futuro entra no treino."},
        ],
    },
    {
        "num": 5, "nome": "O modelo bom demais", "curto": "bom demais",
        "pasta": "trilha/05_o_modelo_bom_demais",
        "campos": [
            {"chave": "colunas_que_vazam", "rotulo": "as colunas que vazam o futuro", "kind": "lista",
             "ref": "leak",
             "porque": "taxa_fraude_cliente foi calculada com o próprio rótulo (vazamento de alvo); "
                       "status só fica 'cancelado' DEPOIS que a fraude é descoberta."},
            {"chave": "auc_honesto", "rotulo": "o AUC honesto, sem as colunas que vazam", "kind": "numero",
             "ref": "auc_honesto", "tol": 0.05,
             "porque": "tirando as colunas que vazam, o AUC cai do 0,99 anunciado para um valor honesto."},
            {"chave": "explicacao", "rotulo": "por que o AUC era alto demais", "kind": "preenchido",
             "gabarito": "o modelo usava colunas que carregavam a resposta; em produção elas não existem na hora da compra"},
        ],
    },
    {
        "num": 6, "nome": "Limites", "curto": "limites",
        "pasta": "trilha/06_limites",
        "campos": [
            {"chave": "vies_presente", "rotulo": "o viés que estes dados têm", "kind": "escolha",
             "opcoes": ["selecao", "sobrevivencia", "medicao"],
             "correta": "selecao",
             "porque": "a Liga só vende em SP, MG e RJ: qualquer conclusão sobre 'o Brasil' sofre "
                       "viés de seleção, porque o resto do país nem entra nos dados."},
            {"chave": "semente_fixa", "rotulo": "os dados usam semente fixa?", "kind": "escolha",
             "opcoes": ["sim", "nao"], "correta": "sim",
             "porque": "o gerador usa semente 42 e data de referência fixa: os dados saem iguais em qualquer máquina."},
            {"chave": "reproduz_igual", "rotulo": "gerar duas vezes dá o mesmo resultado?", "kind": "escolha",
             "opcoes": ["sim", "nao"], "correta": "sim",
             "porque": "sem relógio nem download em tempo de execução, duas gerações são idênticas."},
            {"chave": "verificar_na_ia", "rotulo": "o que conferir numa análise que a IA gerou", "kind": "preenchido",
             "gabarito": "se os números batem com os dados e se nenhuma coluna usada vem do futuro"},
        ],
    },
]

POR_NUM = {e["num"]: e for e in ETAPAS}
ULTIMA = max(POR_NUM)


def refs_extra():
    """Valores de referencia que nao vem de calc.referencias() direto."""
    return {"prazo_dias": 30}


def valor_referencia(ref):
    from liga import calc
    if ref == "leak":
        return sorted(calc.LEAK_ANTIFRAUDE)
    if ref == "do_futuro":
        return sorted(calc.DO_FUTURO)
    extra = refs_extra()
    if ref in extra:
        return extra[ref]
    return calc.referencias()[ref]


def gabarito_valor(campo):
    k = campo["kind"]
    if k == "escolha":
        return campo["correta"]
    if k == "preenchido":
        return campo["gabarito"]
    if k == "numero":
        v = valor_referencia(campo["ref"])
        return ("%g" % v)
    if k == "numero_maior":
        v = valor_referencia(campo["que_ref"])
        return ("%g" % (round(v + 5, 1)))
    if k == "lista":
        return ", ".join(valor_referencia(campo["ref"]))
    raise ValueError(campo)


def modelo_texto(etapa):
    """O texto da folha em branco (respostas/etapaN.txt), com 'Sua vez'."""
    e = POR_NUM[etapa]
    linhas = [
        "# Etapa %d - %s" % (e["num"], e["nome"]),
        '# Troque "Sua vez" pela sua resposta, depois dos dois-pontos.',
        "# As linhas que comecam com # sao so comentario: nao precisa mexer.",
        "",
    ]
    for c in e["campos"]:
        if c["kind"] == "escolha":
            dica = "# %s  (opcoes: %s)" % (c["rotulo"], " | ".join(c["opcoes"]))
        elif c["kind"] == "lista":
            dica = "# %s  (uma lista separada por virgula)" % c["rotulo"]
        elif c["kind"] in ("numero", "numero_maior"):
            dica = "# %s  (um numero)" % c["rotulo"]
        else:
            dica = "# %s  (escreva em uma linha)" % c["rotulo"]
        linhas.append(dica)
        linhas.append("%s: Sua vez" % c["chave"])
        linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"
