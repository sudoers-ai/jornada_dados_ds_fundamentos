# 📖 Glossário

**Baseline (régua).** Quanto acerta quem não usa modelo nenhum e sempre chuta a classe
mais comum. Um modelo só presta se bater o baseline.

**Indicador mensurável.** Um número que dá para medir (a taxa de recompra em 30 dias),
em oposição a um desejo vago ("vender mais", "uma IA boa").

**Vazamento de dados (*data leakage*).** Usar, para prever, uma informação que só existe
**depois** do momento da decisão. O modelo parece ótimo no teste e falha na produção.

**Vazamento de alvo (*target leakage*).** Um caso de vazamento em que a variável carrega
o próprio rótulo dentro de si (ex.: uma média calculada com a própria resposta).

**Maturação do rótulo.** O tempo até se poder confiar no rótulo. A recompra em 30 dias só
é conhecida 30 dias depois: pedidos recentes têm rótulo **imaturo**.

**Divisão temporal.** Separar treino e teste **pelo tempo** (passado para treinar, futuro
para testar), em vez de sortear linhas. Sortear deixa o mesmo cliente nos dois lados.

**Viés de seleção.** Quando os dados não representam a população sobre a qual se quer
concluir (a Liga só vende em SP, MG e RJ: nada se pode dizer sobre "o Brasil").

**Reprodutibilidade.** Rodar duas vezes dá o mesmo resultado: semente fixa, data de
referência fixa, versões fixas, nenhum download em tempo de execução.

**Unidade de análise / grão.** O que é uma linha da tabela (aqui, um pedido).

**AUC.** Uma medida de quão bem um modelo separa as duas classes. Perto de 1 é quase
perfeito — e, quando aparece "perfeito", quase sempre é vazamento, não talento.
