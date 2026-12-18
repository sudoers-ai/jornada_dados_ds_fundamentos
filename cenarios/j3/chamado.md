# Posso usar estas colunas novas no modelo?

**De:** Bianca, de Dados & BI

> O Marketing mandou três colunas novas sobre o cliente, em `chamados/j3_base.csv`:
> `dias_desde_cadastro`, `valor_vida_total` e `total_devolucoes`. Quero usá-las para
> prever a recompra. **Quais posso usar sem vazar o futuro?**

**Está resolvido quando:** você lista só as colunas que já se conhecem na hora da compra e explica por que as outras não entram.

## O que você recebeu

* `chamados/j3_base.csv`: as três colunas novas, para alguns clientes;
* a folha **`chamados/j3.txt`**.

## Como resolver

1. Para cada coluna, pergunte: **isso já se sabe no momento da compra?**
2. `valor_vida_total` e `total_devolucoes` somam o que o cliente fez ao longo de
   **toda a vida** — inclusive compras e devoluções que ainda vão acontecer.
3. Liste em `chamados/j3.txt` só as que podem entrar, e confira: `make conferir c=j3`