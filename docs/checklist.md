# ✅ Checklist do aluno

## Preparação (uma vez)

* [ ] Docker instalado e aberto
* [ ] `make` instalado (no Windows, pelo guia [Preparando o Windows](windows.md))
* [ ] `make verificar` termina com "Tudo certo"
* [ ] `make subir` abre o JupyterLab em http://localhost:9141
* [ ] `make conferir e=0` termina com "Etapa 0 conferida"

## A trilha (6 etapas)

* [ ] 1 — Do pedido à pergunta: `make conferir e=1` ✅
* [ ] 2 — Os dados e as variáveis: `make conferir e=2` ✅
* [ ] 3 — A régua (baseline e critério): `make conferir e=3` ✅
* [ ] 4 — Treino, validação e teste: `make conferir e=4` ✅
* [ ] 5 — O modelo bom demais: `make conferir e=5` ✅
* [ ] 6 — Limites: `make conferir e=6` ✅

## Os chamados do dia a dia

* [ ] 🟢 j1 — `make conferir c=j1` ✅
* [ ] 🟢 j2 — `make conferir c=j2` ✅
* [ ] 🟢 j3 — `make conferir c=j3` ✅
* [ ] 🟡 p1 — `make conferir c=p1` ✅
* [ ] 🟡 p2 — `make conferir c=p2` ✅
* [ ] 🟡 p3 — `make conferir c=p3` ✅
* [ ] 🔴 s1 — `make conferir c=s1` ✅
* [ ] 🔴 s2 — `make conferir c=s2` ✅
* [ ] 🔴 s3 — `make conferir c=s3` ✅

Cada etapa só fecha quando você gravou a sua resposta em `respostas/etapaN.txt`: subir o
ambiente não basta.
