# 🪟 Preparando o Windows (WSL2 + Docker)

A maior parte da turma usa Windows. Siga este guia uma vez (uns 20 minutos). Depois,
**todos os comandos `make` da trilha são digitados no terminal do Ubuntu (WSL)**, nunca no
PowerShell. O JupyterLab, esse sim, você abre no navegador do próprio Windows.

## 1. Instale o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando ele pedir. Vai abrir um Ubuntu: crie um usuário e uma senha.

## 2. Instale o Docker Desktop

Baixe em https://www.docker.com/products/docker-desktop/ e instale. Em
**Settings → Resources → WSL Integration**, ligue a integração com o seu Ubuntu.
Deixe o Docker Desktop aberto.

## 3. Instale o `make` e o git no Ubuntu

No terminal do **Ubuntu** (menu Iniciar → Ubuntu):

```bash
sudo apt update && sudo apt install -y make git
```

## 4. Baixe o repositório

Ainda no Ubuntu, dentro da sua pasta pessoal, uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ds_fundamentos.git
cd jornada_dados_ds_fundamentos
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

> ⚠️ Baixe o repositório **dentro do Ubuntu** (`~/`), não numa pasta do Windows
> (`/mnt/c/...`): no disco do Windows o Docker fica muito mais lento.

## 5. Siga o README

Volte ao [README principal](../README.md), no passo **Confira o terreno** (`make verificar`).
