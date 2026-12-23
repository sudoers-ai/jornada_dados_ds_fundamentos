# 🧪 Liga Sudoers — Fundamentos de Data Science para Analytics e IA

> 🗺️ **Na Jornada, este curso é «A IA que a diretoria pediu».** Você faz o trabalho que vem antes do modelo: vira o desejo numa pergunta, mede a régua certa e diz o que a análise não prova.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_fundamentos) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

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
4. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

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

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_fundamentos.git
cd jornada_dados_ds_fundamentos
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ds_fundamentos ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ds_fundamentos` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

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

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre o que é Data Science, modelagem supervisionada e métricas de classificação.

**O que é Data Science e o papel na equipe**

- [O que é Data Science, afinal?](https://www.youtube.com/shorts/bCnhEoy9ZgM)
- [Ciência de dados é apenas para estatísticos?](https://www.youtube.com/shorts/H_NRCXpXFMM)
- [Não confunda Data Science com Data Engineering](https://www.youtube.com/shorts/Vi6kzSpgGiU)
- [Machine Learning vs Inteligência Artificial: Qual é a diferença?](https://www.youtube.com/shorts/Vo7yEkeOvC8)
- [Introdução ao Data Science, um pouco da jornada. #datascience #bigdata](https://www.youtube.com/shorts/dlQA-kJUR5c)
- [O que REALMENTE fazem os Engenheiros de Dados](https://www.youtube.com/shorts/YoMq30qhiK8)
- [Ciência de Dados Vale a Pena em 2026? Salários e Mercado Real](https://www.youtube.com/shorts/TSBcVqBQwX0)
- [2 mitos sobre dados e IA que você precisa parar de acreditar](https://www.youtube.com/shorts/mIHZFXpcxhc)

**Modelagem supervisionada**

- [Modelagem Supervisionada: o que você vai dominar](https://www.youtube.com/shorts/2gMdevq6ILc)
- [Modelagem Supervisionada em 30 segundos](https://www.youtube.com/shorts/1LEuo8YfkqQ)
- [O que é Modelagem Supervisionada?](https://www.youtube.com/shorts/5gNOQGZpNLY)
- [Como identificar padrões nos dados (com exemplo)](https://www.youtube.com/shorts/lvsWUj6fK7Y)

**Métricas de classificação**

- [Falso Positivo x Falso Negativo: entenda a diferença](https://www.youtube.com/shorts/R64VmSkL-jg)
- [Matriz de Confusão: o que a Precisão e o Recall NÃO te contam](https://www.youtube.com/shorts/BJUpDDMw948)
- [Falso Positivo: quando o modelo acusa um inocente](https://www.youtube.com/shorts/tTtq4vYoOTU)
- [Recall: a métrica que não deixa caso escapar](https://www.youtube.com/shorts/VbYEnyKhR5g)
- [Sensibilidade: quantos doentes seu modelo encontra?](https://www.youtube.com/shorts/qAgx8YLSyNQ)
- [Especificidade: os negativos que o modelo acerta](https://www.youtube.com/shorts/phW8kudmbnI)
- [Acurácia: a métrica mais usada (e a mais perigosa)](https://www.youtube.com/shorts/NpTYKzUGZ4c)
- [Quando NÃO usar a Acurácia](https://www.youtube.com/shorts/kRQX43zV_2Y)
- [Matriz de Confusão: onde mora o Recall](https://www.youtube.com/shorts/XFm_OKrgxCA)
- [Como avaliar seu modelo pela Matriz de Confusão](https://www.youtube.com/shorts/hq9AOHdr2qk)
- [Os erros do modelo ficam fora da diagonal](https://www.youtube.com/shorts/5DfdQbnW1H4)
- [Sensibilidade x Especificidade: qual importa mais?](https://www.youtube.com/shorts/uSo_NZBlDD8)
- [Precisão: das previsões positivas, quantas acertam?](https://www.youtube.com/shorts/0dFPqOGJH5M)
- [A fórmula da Precisão: VP ÷ (VP + FP)](https://www.youtube.com/shorts/lNCa-eJJVy0)
- [A fórmula do Recall: VP ÷ (VP + FN)](https://www.youtube.com/shorts/R8uMKFJXIh8)

**Vieses e bom senso em modelos**

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk)
- [A Importância do Contexto nos Negócios e Modelos Simples](https://www.youtube.com/shorts/SzYp7v8MonU)
- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg) que não ficaram em nenhuma etapa da trilha.

**Fundamentos de Data Science**

- [Aula 02 - Papel do Data Science](https://www.youtube.com/watch?v=f8xyo7QKkwE)
- [Aula 04 - Diferença entre Data Science e Machine Learning](https://www.youtube.com/watch?v=P5ma0mzMVgU)
- [Aula 05 - Um pouco de história](https://www.youtube.com/watch?v=rOvdepjSvvg)
- [Aula 08 - Ciclo de Vida do Data Science](https://www.youtube.com/watch?v=blE14BGlMhk)
- [Aula 09 - Papel da Equipe de Dados](https://www.youtube.com/watch?v=WaRAl1ix00U)
- [Aula 10 - Fluxo de Trabalho do Data Science](https://www.youtube.com/watch?v=TaaVzt0zuqM)
- [Aula 08 - Fluxo de Trabalho em Ciência de Dados](https://www.youtube.com/watch?v=lMcTlxLwEkA)
- [Aula 13 - Estudo de Casos](https://www.youtube.com/watch?v=BsXxfegCdBA)

**Dados e estatística**

- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q)
- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)

**Dados e máquinas que decidem**

- [Dados e o momento atual](https://medium.com/@aquino.vale/dados-e-o-momento-atual-bd043bff50b0) — artigo
- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c) — artigo
- [Capítulo 07 — A Era da Previsão: Quando os Dados Aprenderam a Antecipar](https://medium.com/@aquino.vale/cap%C3%ADtulo-07-a-era-da-previs%C3%A3o-quando-os-dados-aprenderam-a-antecipar-419e235acc4f) — artigo
<!-- videos:fim aprofundar -->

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
