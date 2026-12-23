# -*- coding: utf-8 -*-
"""
Os chamados do dia a dia: um pedido de verdade, com um probleminha no ambiente.

    make cenario c=j1     abre o chamado j1 (cria o cenário e mostra o pedido)
    make dica c=j1        a próxima dica (são 3: onde olhar, o que pensar, como fechar)
    make conferir c=j1    resolvi? sem estragar os dados?
    make cenarios         os chamados: abertos, resolvidos e as dicas vistas
    make cenario c=0      desfaz os chamados abertos (os seus arquivos ficam)

Cada chamado é uma pasta cenarios/<c>/:

    chamado.md            o pedido: "# Título" e "**De:** quem pediu"
    dica1.md a dica3.md   as dicas
    logica.py             o cenário: CAMPOS (a folha), MODELO (cabeçalho),
                          criar_dados(trab), refs(trab), ARQUIVOS

O aluno responde numa folha chamados/<c>.txt (igual às da trilha: troca
"Sua vez" pela resposta). O repositório não sabe de tokens. O relógio, o preço
das dicas e os tokens de conhecimento são da Jornada. O estado fica em .cenarios.json (fora do git).
"""
import datetime
import hashlib
import importlib.util
import json
import os
import re
import shutil
import sys

from liga import avaliar, worksheet
from liga.dados import RAIZ, DADOS, V, A, R, C, N, F

PASTA = os.path.join(RAIZ, "cenarios")
TRABALHO = os.path.join(RAIZ, "chamados")
ESTADO = os.path.join(RAIZ, ".cenarios.json")
ORDEM = ["j1", "j2", "j3", "p1", "p2", "p3", "s1", "s2", "s3"]
NIVEIS = [("j", "🟢 Júnior"), ("p", "🟡 Pleno"), ("s", "🔴 Sênior")]
DICAS = 3


def existentes():
    return [c for c in ORDEM if os.path.isfile(os.path.join(PASTA, c, "chamado.md"))]


def ler_md(c, nome):
    with open(os.path.join(PASTA, c, nome), encoding="utf-8") as f:
        return f.read()


def logica(c):
    caminho = os.path.join(PASTA, c, "logica.py")
    spec = importlib.util.spec_from_file_location("cenario_%s" % c, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def titulo(c):
    return next((l[2:].strip() for l in ler_md(c, "chamado.md").splitlines() if l.startswith("# ")), c)


def folha(c):
    return os.path.join(TRABALHO, c + ".txt")


def para_terminal(md):
    linhas = []
    for l in md.strip().splitlines():
        if re.match(r"^\s*<!--.*-->\s*$", l):  # marcador HTML (ex.: dos videos): so o GitHub mostra
            continue
        if l.startswith("# "):
            l = N + l[2:].strip() + F
        elif l.startswith("## "):
            l = N + l[3:].strip() + F
        elif l.startswith(">"):
            l = C + "│" + F + l[1:]
        l = re.sub(r"\*\*(.+?)\*\*", N + r"\1" + F, l)
        linhas.append("  " + l.replace("`", ""))
    return "\n".join(linhas)


def estado():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            e = json.load(f)
    except (OSError, ValueError):
        e = {}
    for k in ("abertos", "resolvidos", "dicas"):
        e.setdefault(k, {})
    e.setdefault("dados_md5", {})
    return e


def gravar(e):
    with open(ESTADO, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=2)
        f.write("\n")


def agora():
    return datetime.datetime.now().replace(microsecond=0).isoformat()


def md5_dados():
    assinatura = {}
    if os.path.isdir(DADOS):
        for nome in sorted(os.listdir(DADOS)):
            caminho = os.path.join(DADOS, nome)
            if os.path.isfile(caminho):
                with open(caminho, "rb") as f:
                    assinatura[nome] = hashlib.md5(f.read()).hexdigest()
    return assinatura


def desconhecido(c):
    print("%s❌ Chamado desconhecido: %s.%s Os que existem: %s" % (R, c, F, ", ".join(existentes()) or "nenhum"))
    return 1


def modelo_folha(c, mod):
    linhas = [mod.MODELO.rstrip("\n"), ""]
    for campo in mod.CAMPOS:
        if campo["kind"] == "escolha":
            linhas.append("# %s  (opcoes: %s)" % (campo["rotulo"], " | ".join(campo["opcoes"])))
        elif campo["kind"] == "lista":
            linhas.append("# %s  (uma lista separada por virgula)" % campo["rotulo"])
        elif campo["kind"] in ("numero", "numero_maior"):
            linhas.append("# %s  (um numero)" % campo["rotulo"])
        else:
            linhas.append("# %s  (escreva em uma linha)" % campo["rotulo"])
        linhas.append("%s: Sua vez" % campo["chave"])
        linhas.append("")
    return "\n".join(linhas).rstrip() + "\n"


# ------------------------------------------------------------------ comandos
def abrir(c):
    e = estado()
    if c == "0":
        if not e["abertos"]:
            print("  Nenhum chamado aberto. Para ver todos: make cenarios")
            return 0
        for x in list(e["abertos"]):
            mod = logica(x)
            for arq in getattr(mod, "ARQUIVOS", []):
                caminho = os.path.join(TRABALHO, arq)
                if os.path.isfile(caminho):
                    os.remove(caminho)
        print("%s✅ Desfeito(s): %s.%s A sua folha em chamados/ continua lá." % (V, ", ".join(e["abertos"]), F))
        e["abertos"] = {}
        gravar(e)
        return 0
    if c not in existentes():
        return desconhecido(c)

    mod = logica(c)
    os.makedirs(TRABALHO, exist_ok=True)
    mod.criar_dados(TRABALHO)

    destino = folha(c)
    modelo = modelo_folha(c, mod)
    guardado = None
    if os.path.isfile(destino):
        with open(destino, encoding="utf-8") as f:
            if f.read() != modelo:
                guardado = os.path.join(TRABALHO, c + ".anterior.txt")
                shutil.copyfile(destino, guardado)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(modelo)

    e["abertos"][c] = agora()
    e["resolvidos"].pop(c, None)
    if not e["dados_md5"]:
        e["dados_md5"] = md5_dados()
    gravar(e)
    print()
    print(para_terminal(ler_md(c, "chamado.md")))
    print()
    print("  %s📂 A sua folha:%s chamados/%s.txt" % (N, F, c))
    if guardado:
        print("  %s   A versão que você tinha ficou em chamados/%s.anterior.txt%s" % (C, c, F))
    print("  %s✅ Conferir:%s make conferir c=%s" % (N, F, c))
    print("  %s💡 Travou?%s  make dica c=%s" % (N, F, c))
    print()
    print("%s✅ Chamado %s aberto.%s" % (V, c, F))
    return 0


def dica(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"] and c not in e["resolvidos"]:
        print("%s❌ Abra o chamado primeiro:%s make cenario c=%s" % (R, F, c))
        return 1
    vistas = int(e["dicas"].get(c) or 0)
    if vistas >= DICAS:
        print("  Você já viu as %d dicas. Aqui estão de novo:\n" % DICAS)
        for n in range(1, DICAS + 1):
            print(para_terminal(ler_md(c, "dica%d.md" % n)) + "\n")
        return 0
    n = vistas + 1
    print()
    print(para_terminal(ler_md(c, "dica%d.md" % n)))
    print()
    e["dicas"][c] = n
    gravar(e)
    resto = DICAS - n
    print("  %s(dica %d de %d%s)%s" % (C, n, DICAS, "; a próxima: make dica c=%s" % c if resto else "", F))
    return 0


def listar():
    e = estado()
    tem = existentes()
    print()
    print("  %sChamados do dia a dia%s  %s(abra um com: make cenario c=j1)%s" % (N, F, C, F))
    for letra, nome in NIVEIS:
        deste = [c for c in tem if c[0] == letra]
        print()
        if not deste:
            print("  %s  %s(ainda não chegaram)%s" % (nome, C, F))
            continue
        print("  " + nome)
        for c in deste:
            if c in e["resolvidos"]:
                situacao = V + "✅ resolvido" + F
            elif c in e["abertos"]:
                situacao = A + "⏳ aberto" + F
            else:
                situacao = C + "—" + F
            d = int(e["dicas"].get(c) or 0)
            dicas = (" · %d dica%s" % (d, "s" if d > 1 else "")) if d else ""
            print("    %s  %-54s %s%s" % (c, titulo(c)[:54], situacao, dicas))
    print()
    return 0


def conferir(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"]:
        print("%s❌ O chamado %s não está aberto. Abra com: make cenario c=%s%s" % (R, c, c, F))
        return 1
    if e["dados_md5"] and md5_dados() != e["dados_md5"]:
        print("%s❌ Os dados em dados/ mudaram.%s O chamado se resolve na análise, sem mexer nos dados da Liga." % (R, F))
        print("   Volte os dados com: make carregar args=--limpar")
        return 1
    mod = logica(c)
    arq = folha(c)
    if not os.path.isfile(arq):
        print("%s❌ A folha chamados/%s.txt não existe. Reabra: make cenario c=%s%s" % (R, c, c, F))
        return 1
    reads = _ler_folha(arq)
    refs = mod.refs(TRABALHO)
    resultados = avaliar.checar(mod.CAMPOS, reads, lambda k: refs[k], mostrar_numero=True)

    print()
    print("  %s%s%s — %s" % (N, c, F, titulo(c)))
    tudo_ok = True
    primeiro_erro = None
    for ok, texto, detalhes in resultados:
        print("  %s %s" % (V + "✅" + F if ok else R + "❌" + F, texto))
        for d in detalhes:
            print("       %s" % d)
        if not ok:
            tudo_ok = False
            if primeiro_erro is None:
                primeiro_erro = texto
    print()
    if not tudo_ok:
        print("%s❌ Ainda não: %s%s" % (R, primeiro_erro, F))
        return 1
    e["resolvidos"][c] = agora()
    gravar(e)
    print("%s✅ Chamado %s resolvido.%s" % (V, c, F))
    return 0


def _ler_folha(arq):
    preenchidas = {}
    with open(arq, encoding="utf-8") as fh:
        for linha in fh:
            linha = linha.rstrip("\n")
            if not linha.strip() or linha.lstrip().startswith("#") or ":" not in linha:
                continue
            chave, valor = linha.split(":", 1)
            chave, valor = chave.strip(), valor.strip()
            if chave and valor.lower() != worksheet.SENTINELA and valor != "":
                preenchidas[chave] = valor
    return preenchidas


def main(args):
    cmd, c = (args + ["", ""])[:2]
    c = c.strip().lower()
    if cmd == "abrir" and c:
        return abrir(c)
    if cmd == "dica" and c:
        return dica(c)
    if cmd == "conferir" and c:
        return conferir(c)
    if cmd == "listar":
        return listar()
    print("uso: python -m liga.cenarios abrir|dica|conferir <c> | listar")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
