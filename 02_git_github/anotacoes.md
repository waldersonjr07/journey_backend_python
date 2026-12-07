# Git & GitHub

## Fundamentos:
**-Git:** Repositório local
**-GitHub:** Repositório remoto (Rede social)
**-Commit:** Registro permanente das alterações feitas no conjunto de arquivos
**-Branch:** É uma ramificação independente de desenvolvimento que copia os arquivo de um commit específico, permitindo alterações sem modificar a versão original.
**-Merge:** É uma fusão, processo de combinar as alterações feitas em uma branch com outra, unindo os dois históricos de commits em uma única linha de desenvolvimento.

## Fluxo:
-`git init`: Inicia o rastreamento na pasta atual
-`git status`: Mostra arquivos não rastreados/modificados
-`git add .`: Move alterações para Staging Area
-`git commit -m "mensagem"`: Atribui um commit 
-`git push`: Sobe as alterações + commit para o github
-`git log`: Visualizar commits de maneira mais detalhada
-`git log --oneline`: Visualizar commits de maneira minimalista/sem detalhes

## Criando repositório pelo terminal:
# Pré-requisito: ter o `gh` instalado e autenticado (`gh auth login`).

# 1. Inicia o Git na pasta local e faz o primeiro commit
git init
git add .
git commit -m "Primeiro commit"

# 2. Cria o repo no GitHub e já sobe o código (usar --private se quiser privado)
gh repo create nome-do-repo --public --source=. --remote=origin --push

## Revertendo commits:
**-Checkout:** Move o ponteiro (HEAD) para um commit ou branch específico para inspecionar o código antigo ou descartar alterações locais ainda não commitadas, sem apagar o histórico.
    `-git checkout código_do_commit:` Volta para o momento daquele commit, como se tivesse viajado para o passado, HEAD passa a ser naquele commit especificado em "código_do_commit".
    `-git checkou main:` Retorno o HEAD para o momento atual, antes do checkout.
**-Revert:** Cria um novo commit que desfaz as alterações de um commit anterior, mantendo o histórico intacto.
    `-git revert código_do_commit:` Volta pro commit desfazendo as alterações.
    `-git revert --abort:` Cancela o git revert.
**-Reset:** Move o ponteiro da branch atual para trás, apagando commits do histórico local
    `-git reset código_do_commit --hard:` Exclui o histórico de commits que viriam após aquele commit especificado e aquele commit passa a ser o ponto de partida (HEAD).