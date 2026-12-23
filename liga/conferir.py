# -*- coding: utf-8 -*-
"""
A prova de cada etapa: olha o que o aluno gravou na folha de resposta
(respostas/etapaN.txt) e diz, campo a campo, se está certo.

Regra da disciplina: a conferência pede a DECISÃO ou o VALOR que o aluno
gravou, nunca código. E reprova se nada foi gravado (a folha ainda com
"Sua vez").
"""
import sys

from liga import avaliar, contrato, worksheet
from liga.dados import V, A, R, C, N, F


def examinar(etapa):
    """Confere UMA etapa. Devolve (linhas do relatório, pendências)."""
    e = contrato.POR_NUM[etapa]
    linhas, pend = [], []
    reads = worksheet.ler(etapa)
    if reads is None:
        t = "a folha respostas/etapa%d.txt não existe (recupere com: make refazer e=%d)" % (etapa, etapa)
        return ["  %s❌%s %s" % (R, F, t)], [t]
    for ok, texto, detalhes in avaliar.checar(e["campos"], reads, contrato.valor_referencia):
        if ok:
            linhas.append("  %s✅%s %s" % (V, F, texto))
        else:
            if "ainda não respondido" in texto:
                texto = texto + " — abra respostas/etapa%d.txt e troque \"Sua vez\"" % etapa
            pend.append(texto)
            linhas.append("  %s❌%s %s" % (R, F, texto))
            for d in detalhes:
                linhas.append("       %s" % d)
    return linhas, pend


def conferiu(etapa):
    _, pend = examinar(etapa)
    return not pend


def conferir(etapa, silencioso=False):
    e = contrato.POR_NUM[etapa]
    linhas, pend = examinar(etapa)
    if not silencioso:
        print()
        print("%sConferindo a etapa %d - %s%s (%s/README.md)" % (N, etapa, e["nome"], F, e["pasta"]))
        print()
        print("\n".join(linhas))
        print()
        if pend:
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, etapa, F))
            print()
            print("%s❌ %d item(ns) a corrigir em respostas/etapa%d.txt.%s O texto de cada ❌ diz o que falta."
                  % (R, len(pend), etapa, F))
        else:
            print("%s✅ Etapa %d conferida.%s" % (V, etapa, F))
        print()
    return not pend


def main():
    if len(sys.argv) < 2 or not sys.argv[1].isdigit():
        print("uso: python -m liga.conferir N   (N de 1 a %d)" % contrato.ULTIMA)
        return 2
    return 0 if conferir(int(sys.argv[1])) else 1


if __name__ == "__main__":
    raise SystemExit(main())
