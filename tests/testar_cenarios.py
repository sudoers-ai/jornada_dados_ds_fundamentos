# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem copia PASTA/<c>.txt para a folha e confere
                                    que PASSA; antes, cada PASTA/<c>.erradaN.txt e confere
                                    que REPROVA

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json e a pasta chamados/) e guardado antes e devolvido no fim.
"""
import contextlib
import hashlib
import io
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios, dados           # noqa: E402
from liga.dados import R, V, F, C          # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    saida = ANSI.sub("", buf.getvalue())
    linhas = [l.strip() for l in saida.splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def md5_dados():
    assinatura = {}
    if os.path.isdir(dados.DADOS):
        for nome in sorted(os.listdir(dados.DADOS)):
            caminho = os.path.join(dados.DADOS, nome)
            if os.path.isfile(caminho):
                with open(caminho, "rb") as f:
                    assinatura[nome] = hashlib.md5(f.read()).hexdigest()
    return assinatura


def copiar(origem, destino):
    with open(origem, encoding="utf-8") as f:
        conteudo = f.read()
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(conteudo)


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    if not dados.existe():
        from gerador import gerar_dados
        gerar_dados.escrever()

    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        dados_antes = md5_dados()
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler_md(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "logica.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, _ = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou sem resolver (folha em branco)")
            else:
                print("  %s✅%s %s reprova com a folha em branco: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                pasta = os.path.join(RAIZ, solucoes)
                folha = os.path.join(RAIZ, "chamados", c + ".txt")
                for errada in sorted(f for f in os.listdir(pasta)
                                     if re.match(c + r"\.errada\d+\.txt$", f)):
                    copiar(os.path.join(pasta, errada), folha)
                    cod, ultima = rodar("conferir", c)
                    if cod == 0:
                        falhou(c, "a solucao errada %s passou" % errada)
                    else:
                        print("  %s✅%s %s reprova %s: %s%s%s" % (V, F, c, errada, C, ultima, F))
                sol = os.path.join(pasta, c + ".txt")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                    continue
                copiar(sol, folha)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solucao nao passou: " + ultima)
                else:
                    print("  %s✅%s %s aprova a solucao" % (V, F, c))
        rodar("abrir", "0")
        # o desfazer tira os arquivos de cenario de dentro de chamados/
        sobra = []
        for c in tem:
            mod = cenarios.logica(c)
            for arq in getattr(mod, "ARQUIVOS", []):
                if os.path.isfile(os.path.join(RAIZ, "chamados", arq)):
                    sobra.append(arq)
        if sobra:
            falhou("c=0", "o desfazer deixou: " + ", ".join(sobra))
        if md5_dados() != dados_antes:
            falhou("-", "os dados em dados/ mudaram")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
