# ⌨️ Comandos

Todo comando começa com `make` e corresponde a comandos `docker`. Rode-os na pasta do
repositório (no Windows, no terminal do **Ubuntu**).

| Comando | O que faz |
|---|---|
| `make ajuda` | lista todos os comandos |
| `make verificar` | confere Docker, porta e memória antes de subir |
| `make subir` | sobe o JupyterLab e gera os dados da Liga na primeira vez |
| `make status` | onde eu parei? o serviço e o resumo de cada etapa |
| `make conferir e=N` | confere a etapa `N` (0 a 6), campo por campo |
| `make conferir c=j1` | confere um chamado do dia a dia |
| `make gabarito e=N` | escreve uma resposta que passa na etapa `N` |
| `make refazer e=N` | devolve a folha da etapa `N` em branco |
| `make progresso` | o seu placar: quantas etapas já conferiram |
| `make cenario c=j1` | abre um chamado do dia a dia (`c=0` desfaz) |
| `make dica c=j1` | a próxima dica de um chamado |
| `make cenarios` | a lista dos chamados |
| `make carregar` | gera os dados (`args=--limpar` refaz do zero) |
| `make derruba` | para o container, mantendo os seus arquivos |
| `make limpar` | apaga o container (os seus arquivos continuam) |
| `make logs` | segue os logs (`make logs s=jupyter`) |
| `make consertar` | recria o container sem apagar nada |
| `make diagnostico` | junta tudo que o instrutor precisa para te ajudar |

Para quem mantém o repositório: `make testar-trilha`, `make testar-cenarios` e
`make conferir-docs`.
