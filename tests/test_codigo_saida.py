# -*- coding: utf-8 -*-
"""
Confere que a receita 'testar-com-solucao' do Makefile PROPAGA o codigo de saida
do tests/testar_cenarios.py. Com '$' simples em '$?' e '$r', o Make engole as
variaveis do shell e a receita termina em 'exit' sem codigo: um chamado que
reprova (testar_cenarios.py sai !=0) poderia dar FALSO VERDE nas provas
publica (testar-sem-solucao) e privada (testar-com-solucao).

Roda SEM Docker: 'make -n testar-com-solucao' revela a linha que a receita manda
ao shell; trocamos so o comando do teste por um que sai 1 ('false') e
conferimos que o shell ainda termina !=0.

    python tests/test_codigo_saida.py   (ou pytest)
"""
import os
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def linha_da_receita():
    """A linha que 'testar-com-solucao' manda ao shell, revelada por 'make -n'."""
    seco = subprocess.run(
        ["make", "-n", "testar-com-solucao"], cwd=RAIZ,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    ).stdout.decode("utf-8", "replace")
    for linha in seco.splitlines():
        if "testar_cenarios.py" in linha:
            return linha
    raise AssertionError("make -n testar-com-solucao nao mostra a linha do teste")


def codigo_quando_o_teste_reprova():
    """A linha da receita, mas com o comando do teste trocado por 'false' (sai
    1). O resto ('; r=$?; rm -rf saida/solucoes; exit $r') roda como de fato."""
    linha = linha_da_receita()
    _cmd, _sep, resto = linha.partition(";")
    simulada = "false ;" + resto
    # cwd num diretorio vazio: o 'rm -rf saida/solucoes' da receita nao mexe em nada
    with tempfile.TemporaryDirectory() as tmp:
        return subprocess.run(["bash", "-c", simulada], cwd=tmp).returncode


def test_receita_propaga_falha_do_teste():
    assert ";" in linha_da_receita(), "receita de testar-com-solucao sem o shell esperado"
    rc = codigo_quando_o_teste_reprova()
    assert rc != 0, (
        "testar-com-solucao devolveu %d mesmo com o teste reprovando: o codigo de "
        "saida foi perdido ('$?'/'$r' precisam de '$$?'/'$$r' no Makefile) -- "
        "risco de falso verde nas provas" % rc)


if __name__ == "__main__":
    try:
        test_receita_propaga_falha_do_teste()
    except AssertionError as e:
        print("\033[91m[X]\033[0m", e)
        sys.exit(1)
    print("\033[92m[OK] testar-com-solucao propaga a falha do teste.\033[0m")
