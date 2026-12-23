# -*- coding: utf-8 -*-
"""
O avaliador de campos: compara o que o aluno gravou com o que se espera.
Usado pela trilha (liga/conferir.py) e pelos chamados (liga/cenarios.py).

Cada campo é um dict com 'chave', 'rotulo', 'kind' e os extras do tipo
(veja liga/contrato.py). 'reads' é {chave: valor_texto} do que o aluno
preencheu. 'ref' é uma função chave_de_referencia -> valor esperado.
"""


def _num(texto):
    try:
        return float(str(texto).strip().replace("%", "").replace(",", "."))
    except ValueError:
        return None


def _conjunto(texto):
    return {p.strip().lower() for p in str(texto).split(",") if p.strip()}


def checar_campo(campo, reads, ref, mostrar_numero=False):
    """Devolve (ok, texto, detalhes). detalhes é uma lista de linhas extra.

    Nos campos de número, o valor esperado só entra no texto com
    mostrar_numero=True (os chamados). Na trilha a resposta é o próprio
    número, então o texto diz apenas que não bateu."""
    chave, rotulo, kind = campo["chave"], campo["rotulo"], campo["kind"]
    if chave not in reads:
        return False, "%s: ainda não respondido (campo %s)" % (rotulo, chave), []
    valor = reads[chave]

    if kind == "preenchido":
        return True, '%s: "%s"' % (rotulo, valor), []

    if kind == "escolha":
        if valor not in campo["opcoes"]:
            return False, '%s: "%s" não é uma das opções (%s)' % (rotulo, valor, " | ".join(campo["opcoes"])), []
        if valor != campo["correta"]:
            return False, '%s: "%s" ainda não é a resposta certa' % (rotulo, valor), [campo["porque"]]
        return True, "%s: %s" % (rotulo, valor), []

    if kind == "numero":
        v = _num(valor)
        alvo = ref(campo["ref"])
        if v is None:
            return False, '%s: "%s" não é um número' % (rotulo, valor), []
        if abs(v - alvo) > campo.get("tol", 0) + 1e-9:
            texto = ("%s: %s, esperado perto de %g" % (rotulo, valor, alvo) if mostrar_numero
                     else "%s: %s ainda não bate" % (rotulo, valor))
            return False, texto, [campo["porque"]]
        return True, "%s: %s" % (rotulo, valor), []

    if kind == "numero_maior":
        v = _num(valor)
        alvo = ref(campo["que_ref"])
        if v is None:
            return False, '%s: "%s" não é um número' % (rotulo, valor), []
        if not v > alvo:
            texto = ("%s: %s não é maior que %g" % (rotulo, valor, alvo) if mostrar_numero
                     else "%s: %s ainda não bate" % (rotulo, valor))
            return False, texto, [campo["porque"]]
        return True, "%s: %s" % (rotulo, valor), []

    if kind == "lista":
        dado = _conjunto(valor)
        alvo = {x.lower() for x in ref(campo["ref"])}
        faltam, sobram = alvo - dado, dado - alvo
        if not faltam and not sobram:
            return True, "%s: %s" % (rotulo, ", ".join(sorted(dado))), []
        det = []
        if faltam:
            det.append("faltam: %s" % ", ".join(sorted(faltam)))
        if sobram:
            det.append("não deviam estar: %s" % ", ".join(sorted(sobram)))
        det.append(campo["porque"])
        return False, "%s: a lista ainda não bate" % rotulo, det

    raise ValueError(kind)


def checar(campos, reads, ref, mostrar_numero=False):
    return [checar_campo(c, reads, ref, mostrar_numero) for c in campos]
