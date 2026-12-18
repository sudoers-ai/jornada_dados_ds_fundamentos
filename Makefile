# ==========================================================================
# Liga Sudoers - Fundamentos de Data Science para Analytics e IA - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (o serviço e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, campo por campo)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter

export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_JUPYTER

# ---- familia de imagens e momento dos dados (peca comum: liga.mk) ----
# Esta disciplina nao tem banco: o momento (a foto da loja) e entregue como
# ARQUIVOS pelo servico liga-dados num volume so de leitura. Por isso o
# "banco" da peca comum aponta para esse servico e esse volume.
LIGA_SERVICO_DADOS := liga-dados
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
# o momento instalado = a pasta que o volume carrega (ex. v1-padrao-2026-09)
LIGA_CMD_MOMENTO   := $(DC) exec -T jupyter sh -c 'ls -1 /momento 2>/dev/null | head -1'
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso gabarito refazer cenario dica cenarios \
        testar-trilha testar-cenarios conferir-docs testar-docs \
        testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Fundamentos de Data Science"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 do pedido à pergunta,"
	@echo "  2 dados e variáveis, 3 a régua, 4 treino/teste, 5 o modelo bom demais, 6 limites"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe o JupyterLab e gera os dados da Liga na primeira vez
	$(DC) up -d
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@bash scripts/preparar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9141}"
	@echo "  Primeira vez? Continue em trilha/01_do_pedido_a_pergunta/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## gera os dados da Liga (args=--limpar refaz do zero)
	@bash scripts/esperar.sh
	@bash scripts/preparar.sh $(args)

status:      ## onde eu parei? o serviço e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os seus arquivos)
	$(DC) down

limpar:      ## para e APAGA o container (os seus arquivos continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria o container (NAO apaga nada)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9141}"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/conferir.sh "$(e)"; \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   echo "uso: make conferir e=N  (etapa 0 a 6)  ou  make conferir c=j1  (chamado)"; exit 1; \
	 fi

progresso:   ## o seu placar: quantas etapas ja conferiram
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.progresso

gabarito:    ## escreve uma resposta que passa numa etapa (make gabarito e=3)
	@test -n "$(e)" || (echo "uso: make gabarito e=N   (N de 1 a 6)" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.gabarito $(e)

refazer:     ## devolve a folha de uma etapa em branco (make refazer e=3)
	@test -n "$(e)" || (echo "uso: make refazer e=N   (N de 1 a 6)" && exit 1)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -m liga.gabarito --refazer $(e)

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

testar-trilha: ## (manutencao) reprova com nada feito, aplica o gabarito e confere
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

conferir-docs: ## (manutencao) confere links, alvos make e notebooks
	@python3 tests/conferir_docs.py

testar-docs: ## (manutencao) confere docs + sentinela da familia de imagens
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

# Guarda: a prova publica apaga e refaz o seu trabalho (respostas/ e chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz respostas/ e chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@$(NO_JUPYTER) python tests/testar_trilha.py
	@$(NO_JUPYTER) python tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova privada) aplica SOLUCOES= e confere que aprovam e as erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@rm -rf saida/solucoes; mkdir -p saida; cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r
