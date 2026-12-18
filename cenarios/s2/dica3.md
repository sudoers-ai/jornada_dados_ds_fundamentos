**Dica 3: como fechar.** `(d.previsao_execucao1 != d.previsao_execucao2).sum()` conta as discordâncias. A causa é `semente_nao_fixa`, e fixar a semente faz as execuções baterem (`sim`).
