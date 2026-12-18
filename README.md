# 🧪 Liga Sudoers — Fundamentos de Data Science para Analytics e IA

<!-- JORNADA_NOME: pendente -->

> Parte da **Jornada de Dados**. A primeira disciplina de Data Science: antes de
> treinar qualquer modelo, aprender a **fazer a pergunta certa** e a **não se enganar** com
> os dados.
>
> Você trabalha numa **imagem pronta da Jornada** (a mesma de todos os cursos, numa versão
> fixa): não instala nada na máquina e não usa banco de dados. Só precisa de Docker e
> `make`.

A diretoria chega com um pedido: **"quero uma IA para vender mais"**. Esta disciplina é
sobre o trabalho que vem **antes** do modelo — transformar o desejo numa pergunta
respondível, separar o que se sabe do que vem do futuro, medir a régua certa, e dizer
com honestidade o que a análise **não** prova.

Você trabalha em **notebooks prontos**: lê, muda valores e **decide**. Não precisa saber
programar para começar.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Pergunta respondível** | "Que decisão esta previsão apoia, e como mede o sucesso?" |
| **Vazamento de dados** | "Esta coluna já existe na hora da decisão?" |
| **Baseline** | "Quanto acerta quem não usa modelo nenhum?" |
| **Divisão temporal** | "Estou testando o futuro ou o passado?" |
| **Maturação do rótulo** | "Este rótulo já pode ser confiado?" |
| **Viés e reprodutibilidade** | "Sobre quem vale esta conclusão, e ela sai igual de novo?" |

Ao final você terá montado a **ficha de um problema analítico** de ponta a ponta, e visto,
com os próprios olhos, por que um modelo com "AUC de 0,99" pode ser um desastre.

---

## 🧭 Como a disciplina funciona

```
  VOCÊ LÊ E DECIDE            O REPOSITÓRIO CONFERE              VOCÊ VÊ O EFEITO
┌─────────────────┐       ┌───────────────────────────┐       ┌──────────────────────┐
│ notebook pronto │       │ make conferir e=N         │       │ a sua ficha do        │
│ no JupyterLab   │ ────► │  lê respostas/etapaN.txt  │ ────► │ problema, completa    │
│ (você só lê)    │       │  ✅ certo  ❌ o que falta  │       │ e defensável          │
└─────────────────┘       └───────────────────────────┘       └──────────────────────┘
```

1. **Cada etapa é um notebook guiado.** Ele carrega os dados, mostra a conta e explica o
   conceito. Você roda célula por célula e **lê**.
2. **Você decide numa folha.** Cada etapa tem uma folha `respostas/etapaN.txt`: você troca
   "Sua vez" pela sua resposta (uma escolha, um número, uma frase). **Não é código.**
3. **A conferência pede a sua decisão.** `make conferir e=N` lê a folha e diz, campo a
   campo, o que está certo. Enquanto houver "Sua vez", ela reprova: subir o ambiente não
   basta.
4. **Travou?** `make gabarito e=N` escreve uma resposta que passa, para você comparar.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`** — todos os comandos da trilha começam com ele
* [ ] ~2 GB de RAM livres e ~3 GB de disco (a imagem da Jornada)
* [ ] Um navegador (o JupyterLab abre nele)

> **Você não precisa instalar Python, Jupyter nem pandas.** Tudo roda dentro de um
> container.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** (WSL2, Docker Desktop
e `make`). Depois, continue daqui.

> ⚠️ No Windows, **todos os comandos da trilha são digitados no terminal do Ubuntu
> (WSL)**, nunca no PowerShell. O JupyterLab você abre no navegador do próprio Windows.

### 🐧 Estou no Linux ou no Mac

Além do Docker, falta só o `make`: `sudo apt install make` (Ubuntu/Debian),
`sudo dnf install make` (Fedora) ou `xcode-select --install` (Mac).

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

```bash
cd ~
git clone https://github.com/sudoers-ai/jornada_dados_ds_fundamentos.git
cd jornada_dados_ds_fundamentos
```

### 2. Confira o terreno

```bash
make verificar
```

### 3. Suba o ambiente

```bash
make subir
```

Na primeira vez ele **baixa a imagem da Jornada** (alguns minutos) e **gera os dados da
Liga** a partir do momento `v1-padrao-2026-09`. No fim, abra o JupyterLab em
**http://localhost:9141** (ele abre direto na pasta `notebooks`, sem pedir senha).

> Quer separar o download da subida? `make instalar` baixa a imagem antes; `make subir`
> sobe o ambiente e gera os dados.

### 4. Veja onde você está

```bash
make status
```

A linha com ➡️ diz qual etapa fazer, qual notebook abrir e qual folha preencher.

### 5. Confira o ambiente (etapa 0)

```bash
make conferir e=0
```

Cinco ✅ e a frase **Etapa 0 conferida**: pode começar a trilha.

---

## 🗺️ A trilha

Cada etapa tem um **roteiro** (em `trilha/`), um **notebook** (em `notebooks/`) e uma
**folha de resposta** (em `respostas/`). Leia o roteiro, rode o notebook, preencha a folha.

| # | Etapa | Notebook | Você decide | A prova |
|---|---|---|---|---|
| 1 | [Do pedido à pergunta](./trilha/01_do_pedido_a_pergunta/README.md) | `01_do_pedido_a_pergunta` | a ficha: decisão, indicador, prazo | indicador mensurável e prazo |
| 2 | [Os dados e as variáveis](./trilha/02_dados_e_variaveis/README.md) | `02_dados_e_variaveis` | o que vem do futuro | as variáveis do futuro apontadas |
| 3 | [A régua](./trilha/03_a_regua/README.md) | `03_a_regua` | o baseline e o critério | o baseline medido no período certo |
| 4 | [Treino, validação e teste](./trilha/04_treino_validacao_teste/README.md) | `04_treino_validacao_teste` | a divisão pelo tempo | nenhum cliente ou data vaza |
| 5 | [O modelo bom demais](./trilha/05_o_modelo_bom_demais/README.md) | `05_o_modelo_bom_demais` | onde está o vazamento | o leakage encontrado e explicado |
| 6 | [Limites](./trilha/06_limites/README.md) | `06_limites` | viés, reprodutibilidade e IA | o documento de limites completo |

Tempo estimado: de 2 a 4 horas. O ambiente guarda o seu progresso entre uma aula e outra.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # onde eu parei? o serviço e o resumo de cada etapa
make conferir e=3    # fiz certo?     a etapa 3, campo por campo
make progresso       # o seu placar
```

| Símbolo | Quer dizer |
|---|---|
| ✅ | está feito e certo |
| ❌ | falta, ou ficou diferente do esperado (o texto diz o que resolve) |
| ⬜ | ainda não feito |

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da Liga abre um chamado, e o problema
aparece no seu ambiente. São 9 chamados: 3 🟢 Júnior (`j1` a `j3`), 3 🟡 Pleno (`p1` a
`p3`) e 3 🔴 Sênior (`s1` a `s3`), do mais simples ao mais difícil.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: cria o cenário e mostra o pedido |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | resolveu? sem estragar os dados? |
| `make cenario c=0` | desfaz os chamados abertos (a sua folha fica) |

Cada chamado entrega uma resposta numa folha `chamados/j1.txt` (igual às da trilha). O
problema se resolve na **análise**: mexer nos dados da Liga não resolve, e a conferência
percebe.

> Quem é da Liga Sudoers (Os escolhidos) abre os chamados pela **Jornada**, na tela
> **Meu trabalho**, onde cada chamado vale 🪙 tokens de conhecimento.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🚪 O que subiu

| Serviço | Endereço | Para quê |
|---|---|---|
| **JupyterLab** | http://localhost:9141 | onde você lê e trabalha |

Os dados ficam em arquivos, na pasta `dados/`: 500 clientes e 5.000 pedidos do momento
`v1-padrao-2026-09` da Liga, gerados no `make subir` e iguais em qualquer máquina. As
suas respostas ficam em `respostas/`.

---

## 📺 Recursos complementares

Vídeos do canal da Sudoers, no [Curso do Data Science até o Machine
Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg). São opcionais; cada
roteiro indica os da sua etapa.

**Para começar**
- [Aula 01 - O que é Data Science](https://www.youtube.com/watch?v=OXYIyYiO1Dw&list=PLG3GQy8QFLFg) (3 min)
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM&list=PLG3GQy8QFLFg) (3 min)
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU&list=PLG3GQy8QFLFg) (29 min)

**A régua e a avaliação (etapa 3)**
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg) (11 min)
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88&list=PLG3GQy8QFLFg) (7 min)

**Vieses e responsabilidade (etapa 6)**
- [Aula 11 - Ética de um Data Science](https://www.youtube.com/watch?v=V9pl4i03O5w&list=PLG3GQy8QFLFg) (9 min)
- [Aula 12 - Viés e Responsabilidade](https://www.youtube.com/watch?v=kmfpmDpcOuY&list=PLG3GQy8QFLFg) (13 min)

Deixe seu like e comentário nos vídeos: isso ajuda e incentiva o nosso trabalho.

---

## 📚 Material de apoio

* [📖 Glossário](./docs/glossario.md) — baseline, vazamento, maturação, viés... em português claro
* [🪟 Preparando o Windows](./docs/windows.md) — WSL2, Docker Desktop e `make`
* [✅ Checklist do aluno](./docs/checklist.md) — para marcar o que já fez
* [❓ FAQ](./docs/faq.md) — erros comuns e como resolver
* [⌨️ Comandos](./docs/comandos.md) — todo `make` e o que ele faz

---

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_do_pedido_a_pergunta/README.md](./trilha/01_do_pedido_a_pergunta/README.md)
