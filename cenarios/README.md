# Como os chamados do dia a dia são feitos

> Documento de quem **mantém** o repositório. O aluno não precisa dele: para ele, os
> chamados funcionam como em [README · Chamados do dia a dia](../README.md#-chamados-do-dia-a-dia).

Cada chamado é uma pasta `cenarios/<c>/` (`j1` a `j3`, depois `p1` a `p3` e `s1` a `s3`):

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título` e `**De:** quem pediu` |
| `dica1.md` a `dica3.md` | as três dicas (onde olhar, o que pensar, como fechar) |
| `logica.py` | o cenário em Python (veja abaixo) |

O `logica.py` expõe:

- **`MODELO`**: o cabeçalho da folha de resposta do aluno (`chamados/<c>.txt`);
- **`CAMPOS`**: a lista de campos da folha, no mesmo formato da trilha
  (`liga/contrato.py`): `escolha`, `numero`, `lista` ou `preenchido`;
- **`ARQUIVOS`**: os arquivos de dados que o cenário cria em `chamados/`;
- **`criar_dados(trab)`**: escreve esses arquivos (sempre determinísticos, com semente fixa);
- **`refs(trab)`**: os valores esperados dos campos `numero`/`lista`, calculados dos dados do cenário.

O motor (`liga/cenarios.py`) cuida do resto: abre o chamado, gera a folha com "Sua vez",
mostra as dicas, confere campo a campo e desfaz. O estado fica em `.cenarios.json`
(fora do git). Os chamados **só leem** `dados/`: a conferência barra se os dados da Liga
mudarem (`make conferir c=<c>` faz essa guarda).

## Como o aluno usa

```bash
make cenario c=j1      # abre o chamado: cria o cenário e mostra o pedido
make dica c=j1         # a próxima dica
make conferir c=j1     # resolvi? sem estragar os dados?
make cenarios          # a lista: abertos, resolvidos e as dicas vistas
make cenario c=0       # desfaz os abertos (a folha continua lá)
```

## Os chamados desta disciplina

### 🟢 Júnior (entrega 1)

| | Chamado | Pede |
|---|---|---|
| `j1` | Quanto acerta quem não usa modelo nenhum? | o baseline (etapa 3) |
| `j2` | A recompra caiu nas últimas semanas, está ruim? | período maduro / rótulo imaturo (etapa 3) |
| `j3` | Posso usar estas colunas novas no modelo? | achar o vazamento (etapa 2) |

### 🟡 Pleno (entrega 2)

| | Chamado | Pede |
|---|---|---|
| `p1` | O modelo acerta 99%, podemos lançar? | a régua num evento raro (etapa 3) |
| `p2` | No teste é ótimo, na vida real decepciona | a divisão por tempo (etapa 4) |
| `p3` | "Uma IA para vender mais": o que prometer? | a pergunta respondível (etapa 1) |

### 🔴 Sênior (entrega 2)

| | Chamado | Pede |
|---|---|---|
| `s1` | Ele funciona para todos os clientes? | o viés de seleção (etapa 6) |
| `s2` | Treinamos igual e deu diferente | a reprodutibilidade (etapa 6) |
| `s3` | A retenção está em 95%, podemos comemorar? | o viés de sobrevivência (etapa 6) |

## As soluções

As soluções e as causas **não ficam neste repositório** (ele é público). Ficam numa pasta
privada, com a resposta certa em `<c>.txt` e pelo menos duas erradas em `<c>.errada1.txt`,
`<c>.errada2.txt`... O teste `make testar-cenarios s=<pasta>` confere que a certa passa
e cada errada reprova.
