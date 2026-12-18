# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso"""
from liga import contrato
from liga.dados import C, F, N, V, A
from liga.conferir import conferiu


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for e in contrato.ETAPAS:
        ok = conferiu(e["num"])
        if ok:
            feitas += 1
            estado = "%s✅ conferida%s" % (V, F)
        else:
            estado = "%s⏳ a fazer (respostas/etapa%d.txt)%s" % (C, e["num"], F)
        print("  Etapa %d  %-30s %s" % (e["num"], e["nome"], estado))
    total = len(contrato.ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Agora os chamados do dia a dia: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
