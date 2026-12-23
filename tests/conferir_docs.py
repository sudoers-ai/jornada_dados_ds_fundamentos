# -*- coding: utf-8 -*-
"""
Confere se a documentacao, os notebooks e as folhas dizem a MESMA coisa.
Ferramenta de quem MANTEM o repositorio. Roda sem banco e sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo citado nos .md e nos notebooks existe;
  2. todo "make <alvo>" citado existe no Makefile;
  3. todo "e=<etapa>" citado e uma etapa da trilha (0 a 6);
  4. cada etapa do contrato tem roteiro, notebook e folha de resposta;
  5. os notebooks estao em dia com as fontes em scripts/notebooks/;
  6. os notebooks estao SEM saida (o aluno os recebe limpos);
  7. nenhum arquivo, alvo do Makefile ou resposta de gabarito (fica so no privado);
  8. na trilha, a conferencia de um campo de numero nao mostra o numero esperado.
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "dados", "chamados"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links -----------------------------------------------------------------
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"\x60[^\x60]*\x60", "", re.sub(r"\x60\x60\x60.*?\x60\x60\x60", "", texto, flags=re.S))
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. make e etapas -----------------------------------------------------
alvos_make = set()
for _mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, _mk)):
        alvos_make |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler(_mk), re.M))
ETAPAS = {str(n) for n in range(0, 7)} | {"N"}
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n\x60|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: 'make %s' nao existe no Makefile" % (arq, alvo))
        if alvo == "conferir":
            for e in re.findall(r"\be=(\w+)", resto):
                if e not in ETAPAS:
                    erros.append("%s: 'make conferir e=%s': a trilha vai de 0 a 6" % (arq, e))

# 4. cada etapa tem roteiro, notebook e folha ------------------------------
sys.path.insert(0, RAIZ)
from liga import contrato                               # noqa: E402
n_etapas = 0
for e in contrato.ETAPAS:
    n_etapas += 1
    for alvo in ("%s/README.md" % e["pasta"],
                 "respostas/etapa%d.txt" % e["num"]):
        if not os.path.exists(os.path.join(RAIZ, alvo)):
            erros.append("etapa %d: falta %s" % (e["num"], alvo))
    import glob
    if not glob.glob(os.path.join(RAIZ, "notebooks", "%02d_*.ipynb" % e["num"])):
        erros.append("etapa %d: falta o notebook em notebooks/" % e["num"])

# 5. notebooks em dia com as fontes ----------------------------------------
n_nb = 0
for fonte in sorted(arquivos(".txt")):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    n_nb += 1
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode scripts/gerar_notebooks.py)" % nb)
        continue
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    cel = ["".join(c["source"]).strip() for c in json.loads(ler(nb))["cells"]]
    for bloco in blocos:
        if bloco and bloco not in cel:
            erros.append("%s: desatualizado em relacao a %s (rode scripts/gerar_notebooks.py)" % (nb, fonte))
            break

# 6. notebooks sem saida ----------------------------------------------------
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe os notebooks limpos: "
                     "git checkout %s" % (nb, len(rodadas), nb))

# gabarito: a resposta das etapas fica so no repositorio privado ------------
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in (".git", "saida", "__pycache__", ".ipynb_checkpoints")]
    for n in pastas + nomes:
        if n.lower().startswith("gabarito"):
            erros.append("%s: gabarito no repositorio publico (ele fica so no privado)"
                         % os.path.relpath(os.path.join(raiz, n), RAIZ))
for mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, mk)):
        with open(os.path.join(RAIZ, mk), encoding="utf-8") as fh:
            if re.search(r"^gabarito[a-zA-Z0-9_-]*:", fh.read(), re.M):
                erros.append("%s: o alvo make gabarito voltou (o gabarito fica so no privado)" % mk)

if hasattr(contrato, "gabarito_valor") or any("gabarito" in c for e in contrato.ETAPAS for c in e["campos"]):
    erros.append("liga/contrato.py: a resposta de exemplo voltou (o gabarito fica so no privado)")

# na trilha a resposta e o numero: o erro nao pode mostrar o esperado -------
from liga import avaliar                                # noqa: E402
for e in contrato.ETAPAS:
    for campo in e["campos"]:
        if campo["kind"] not in ("numero", "numero_maior"):
            continue
        chave_ref = campo.get("ref") or campo.get("que_ref")
        alvo = contrato.refs_extra().get(chave_ref, 4242.5)     # valor inventado para os calculados
        ok, texto, detalhes = avaliar.checar([campo], {campo["chave"]: "-7"}, lambda k: alvo)[0]
        if ok or re.search(r"(?<![\d.,])%s(?!\d)" % re.escape("%g" % alvo), " ".join([texto] + detalhes)):
            erros.append("etapa %d, campo %s: a conferencia mostra o numero esperado" % (e["num"], campo["chave"]))

print("links: %d   comandos make: %d   etapas: %d   notebooks: %d" % (n_links, n_make, n_etapas, n_nb))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao, notebooks e folhas consistentes.%s" % (V, F))
