# ❓ FAQ

**`make: command not found`**
No Windows, você provavelmente está no PowerShell — abra o terminal do **Ubuntu**. No
Linux/Mac: `sudo apt install make` (ou `xcode-select --install` no Mac).

**A porta 9141 está ocupada**
Abra o arquivo `.env` e troque `PORTA_JUPYTER=9141` por outra, por exemplo
`PORTA_JUPYTER=9151`. Depois `make subir` de novo.

**O navegador não abre `localhost:9141`**
`make status`. Se a bolinha do `jupyter` não estiver verde, `make subir`. Se continuar,
`make consertar`.

**`make conferir e=N` diz "ainda não respondido"**
Você deixou um "Sua vez" na folha. Abra `respostas/etapaN.txt`, troque o "Sua vez" pela
sua resposta e salve. A conferência lê o arquivo salvo.

**Apaguei ou bagunçei a folha de uma etapa**
`make refazer e=N` devolve a folha em branco. Os seus dados e os outros arquivos não
são tocados.

**`ModuleNotFoundError: No module named 'liga'`** (dentro do notebook)
O notebook foi aberto fora da pasta `notebooks`. Feche e abra pelo painel da esquerda,
dentro de `notebooks/`.

**Os números do notebook batem com os meus colegas?**
Sim. Os dados saem de um gerador com semente fixa: são iguais em qualquer máquina.

Ainda travado? `make diagnostico` e mande a saída para o instrutor.
