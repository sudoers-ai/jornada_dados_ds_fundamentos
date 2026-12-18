# -*- coding: utf-8 -*-
"""Confere que dados/*.csv batem com o MOMENTO declarado. Chamado pelo
scripts/liga_momento.sh (conferir). So imprime aprovado/reprovado."""
import hashlib
import os
import sys

import pandas as pd

from liga.dados import V, R, F

mom = os.environ.get("MOMENTO", "")
esperado = os.environ.get("ESPERADO_MD5", "")
gen = os.path.join("gerador", "liga_sudoers_gen.py")
md5 = hashlib.md5(open(gen, "rb").read()).hexdigest()
nc = len(pd.read_csv("dados/clientes.csv"))
npd = len(pd.read_csv("dados/pedidos.csv"))

ok = True
if esperado and md5 != esperado:
    print("  %sX%s o gerador do momento nao bate (md5 %s, esperado %s)" % (R, F, md5, esperado))
    ok = False
if (nc, npd) != (500, 5000):
    print("  %sX%s contagens fora do momento: %d clientes, %d pedidos (esperado 500 / 5000)" % (R, F, nc, npd))
    ok = False
if ok:
    print("  %sOK%s dados conferem com o momento %s (500 clientes, 5000 pedidos)." % (V, F, mom))
sys.exit(0 if ok else 1)
