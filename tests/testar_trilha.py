# -*- coding: utf-8 -*-
"""
Testa a trilha inteira, do jeito que o aluno faria. Ferramenta de quem MANTEM
o repositorio:

    make testar-trilha                  prova sem solucao:
       1. com as folhas em branco (nada feito), make conferir REPROVA cada etapa;
       2. roda todos os notebooks sem erro;
    Com --com-solucao (so no make testar-com-solucao, com a pasta privada):
       3. com a solucao aplicada, make conferir PASSA em todas as etapas.
    make testar-trilha args="--notebook 03"   roda SO um notebook (sem mexer nas folhas)

As folhas de resposta do aluno sao guardadas antes e devolvidas no fim.
Falha se algum notebook quebra, se uma etapa PASSA com nada feito, ou se a
solucao NAO passa.
"""
import glob
import os
import shutil
import sys
import tempfile
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import contrato, dados           # noqa: E402
from liga.dados import R, V, F, C          # noqa: E402
from liga.conferir import conferiu         # noqa: E402
from liga.refazer import restaurar         # noqa: E402

RESP = os.path.join(RAIZ, "respostas")


def rodar_notebook(caminho):
    nome = os.path.basename(caminho)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    ep = ExecutePreprocessor(timeout=300, kernel_name="python3")
    try:
        ep.preprocess(nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    except Exception as e:                  # noqa: BLE001
        print("%s❌ %s quebrou:%s\n%s" % (R, nome, F, str(e)[-1500:]))
        return False
    print("  %s✅%s %-32s %s(%.0fs)%s" % (V, F, nome, C, time.time() - inicio, F))
    return True


def main():
    aplicar = None
    if "--com-solucao" in sys.argv:
        from liga.gabarito import aplicar   # vem da pasta privada (trilha_privada.sh)

    if not dados.existe():
        print("Gerando os dados da Liga...")
        from gerador import gerar_dados
        gerar_dados.escrever()

    # um notebook so, sem mexer nas folhas
    if "--notebook" in sys.argv:
        prefixo = sys.argv[sys.argv.index("--notebook") + 1:][:1]
        achados = sorted(glob.glob(os.path.join(RAIZ, "notebooks", "%s*.ipynb" % (prefixo[0] if prefixo else "?"))))
        if len(achados) != 1:
            print('uso: make testar-trilha args="--notebook 03"   (o numero do notebook, 01 a 06)')
            return 2
        return 0 if rodar_notebook(achados[0]) else 1

    guarda = tempfile.mkdtemp()
    if os.path.isdir(RESP):
        shutil.copytree(RESP, os.path.join(guarda, "respostas"))
    erros = []
    try:
        # 1) nada feito: as folhas em branco TEM que reprovar
        print("1) com as folhas em branco, make conferir reprova cada etapa:")
        for e in contrato.ETAPAS:
            restaurar(e["num"])
        reprovou = 0
        for e in contrato.ETAPAS:
            if conferiu(e["num"]):
                erros.append("etapa %d passou com a folha em branco" % e["num"])
                print("  %s❌%s etapa %d passou sem nada feito" % (R, F, e["num"]))
            else:
                reprovou += 1
                print("  %s✅%s etapa %d reprova com nada feito" % (V, F, e["num"]))

        # 2) os notebooks rodam sem erro
        print("\n2) os notebooks rodam sem erro:")
        for caminho in sorted(glob.glob(os.path.join(RAIZ, "notebooks", "*.ipynb"))):
            if not rodar_notebook(caminho):
                erros.append("notebook %s quebrou" % os.path.basename(caminho))

        if aplicar:
            # 3) com a solucao, todas passam
            print("\n3) com a solucao, make conferir passa em todas:")
            passou = 0
            for e in contrato.ETAPAS:
                aplicar(e["num"])
                if conferiu(e["num"]):
                    passou += 1
                    print("  %s✅%s etapa %d conferida com a solucao" % (V, F, e["num"]))
                else:
                    erros.append("etapa %d nao passou nem com a solucao" % e["num"])
                    print("  %s❌%s etapa %d NAO passou com a solucao" % (R, F, e["num"]))
    finally:
        if os.path.isdir(RESP):
            shutil.rmtree(RESP)
        shutil.copytree(os.path.join(guarda, "respostas"), RESP)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) na trilha.%s" % (R, len(erros), F))
        for x in erros:
            print("   -", x)
        return 1
    print("%s✅ Trilha ok: %d etapas reprovam com nada feito%s.%s"
          % (V, len(contrato.ETAPAS), " e passam com a solucao" if aplicar else "", F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
