# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status          -> make status
    python -m liga.trilha conferir N       -> make conferir e=N   (N de 0 a 6)

Olha o ESTADO do ambiente (os dados em dados/, as folhas em respostas/) e, da
etapa 1 em diante, o que o aluno gravou. A etapa 0 é o ambiente.
"""
import glob
import os
import sys
import urllib.request

from liga import contrato, dados
from liga.dados import V, A, R, C, N, F
from liga.conferir import examinar, conferiu

RAIZ = dados.RAIZ
PORTA_JUPYTER = os.getenv("PORTA_JUPYTER") or "9141"
JUPYTER = "http://localhost:%s" % PORTA_JUPYTER
ULTIMA = contrato.ULTIMA
N_NOTEBOOKS = ULTIMA  # um notebook por etapa


def notebook(n):
    achados = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % n)))
    return os.path.basename(achados[0]) if achados else None


def roteiro(n):
    if n == 0:
        return "README.md"
    return contrato.POR_NUM[n]["pasta"] + "/README.md"


def jupyter_responde():
    try:
        with urllib.request.urlopen("http://localhost:8888/api", timeout=5) as r:
            return r.status == 200
    except Exception:
        return False


# ------------------------------------------------------------------ etapa 0
def conferir_ambiente():
    linhas, pend = [], []

    def ok(t):
        linhas.append("  %s✅%s %s" % (V, F, t))

    def erro(t):
        pend.append(t)
        linhas.append("  %s❌%s %s" % (R, F, t))

    if jupyter_responde():
        ok("JupyterLab responde: %s" % JUPYTER)
    else:
        erro("o JupyterLab não respondeu (make logs s=jupyter; se precisar, make consertar)")

    if dados.existe():
        ped = dados.pedidos()
        ok("dados da Liga gerados: %s pedidos, de %s a %s"
           % (dados.milhar(len(ped)), ped.data_pedido.min().date(), ped.data_pedido.max().date()))
    else:
        erro("os dados da Liga ainda não foram gerados (make carregar)")

    faltam_nb = [n for n in range(1, N_NOTEBOOKS + 1) if not notebook(n)]
    if not faltam_nb:
        ok("os %d notebooks da trilha estão na pasta notebooks/" % N_NOTEBOOKS)
    else:
        erro("faltam notebooks das etapas %s (git checkout -- notebooks/)"
             % ", ".join(str(n) for n in faltam_nb))

    faltam_fo = [e["num"] for e in contrato.ETAPAS
                 if not os.path.isfile(os.path.join(RAIZ, "respostas", "etapa%d.txt" % e["num"]))]
    if not faltam_fo:
        ok("as %d folhas de resposta estão em respostas/" % len(contrato.ETAPAS))
    else:
        erro("faltam folhas em respostas/: %s (git checkout -- respostas/)"
             % ", ".join("etapa%d.txt" % n for n in faltam_fo))

    return linhas, pend


# --------------------------------------------------------------- conferir e=N
def cmd_conferir(n):
    print()
    if n == 0:
        print("%sConferindo a etapa 0 - Ambiente%s (README.md)" % (N, F))
        print()
        linhas, pend = conferir_ambiente()
    else:
        e = contrato.POR_NUM[n]
        print("%sConferindo a etapa %d - %s%s (%s/README.md)" % (N, n, e["nome"], F, e["pasta"]))
        print()
        linhas, pend = examinar(n)
    print("\n".join(linhas))
    print()
    seguinte = roteiro(n + 1) if n < ULTIMA else "cenarios/README.md"
    if pend:
        if n > 0:
            print("   %s🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode make conferir e=%d para ver o que falta e peça "
                  "ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado "
                  "ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde "
                  "com uma dica enigmática, nunca com a resposta pronta.%s" % (C, n, F))
            print()
        print("%s❌ %d item(ns) a corrigir.%s O texto de cada ❌ diz o que falta. Roteiro: %s"
              % (R, len(pend), F, roteiro(n)))
        print()
        return 1
    print("%s✅ Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


# --------------------------------------------------------------------- status
def marca(feito):
    return "%s✅%s" % (V, F) if feito else "%s⬜%s" % (C, F)


def cmd_status():
    print()
    if not jupyter_responde():
        print("  %sserviços%s  0 de 1 pronto   %s○ jupyter%s" % (N, F, C, F))
        print()
        print("  Suba o ambiente com %smake subir%s." % (N, F))
        print()
        return 0
    print("  %sserviços%s  1 de 1 pronto   %s● jupyter%s" % (N, F, V, F))
    print()
    amb_linhas, amb_pend = conferir_ambiente()
    print("  %s0 %-20s%s %s" % (N, "ambiente", F, marca(not amb_pend)
          + (" tudo no ar" if not amb_pend else " %d pendência(s): make conferir e=0" % len(amb_pend))))

    feita = {}
    for e in contrato.ETAPAS:
        n = e["num"]
        _, pend = examinar(n)
        feita[n] = not pend
        if pend:
            texto = "%s⬜%s respostas/etapa%d.txt (%d a responder)" % (C, F, n, len(pend))
        else:
            texto = "%s✅%s respostas/etapa%d.txt" % (V, F, n)
        print("  %s%d %-20s%s %s" % (N, n, e["curto"], F, texto))
    print()
    proxima = next((e["num"] for e in contrato.ETAPAS if not feita[e["num"]]), None)
    if proxima is None:
        print("  %s🏁 Trilha concluída.%s Agora os chamados do dia a dia: make cenarios" % (V, F))
    else:
        e = contrato.POR_NUM[proxima]
        print("  %s➡️  Continue na etapa %d - %s%s" % (N, proxima, e["nome"], F))
        print("     roteiro:  %s/README.md" % e["pasta"])
        print("     notebook: %s   (no JupyterLab: %s)" % (notebook(proxima) or "-", JUPYTER))
        print("     a sua resposta: respostas/etapa%d.txt" % proxima)
    print("  %sO detalhe de uma etapa: make conferir e=%d   (de 0 a %d)%s"
          % (C, proxima if proxima is not None else ULTIMA, ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= ULTIMA:
        return cmd_conferir(int(args[1]))
    print("uso: python -m liga.trilha status | conferir N   (N de 0 a %d)" % ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
