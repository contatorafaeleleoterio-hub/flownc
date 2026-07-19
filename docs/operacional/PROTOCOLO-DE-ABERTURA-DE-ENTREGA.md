# Protocolo — Abertura de arquivo de entrega + pasta no Explorer

Objetivo: abrir um arquivo HTML de entrega (ex.: `_sessao/entrega.html`) no navegador padrão e, quando pedido, abrir a pasta que o contém no Explorer do Windows. Para uso por qualquer agente, sem variação de comando.

## Pré-requisito
- Caminho absoluto do arquivo. Se vier como `file:///c:/...`, converter para caminho Windows normal antes de usar (trocar `file:///` por nada, `/` por `\`).

## Passo 1 — Abrir o arquivo no navegador padrão
Comando (PowerShell tool):
```powershell
Start-Process "CAMINHO\ABSOLUTO\ARQUIVO.html"
```
Exemplo real executado:
```powershell
Start-Process "C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\_sessao\entrega.html"
```
`Start-Process` com um `.html` chama o handler padrão do Windows (navegador padrão do usuário). Não precisa `-Verb open` nem informar o nome do navegador.

## Passo 2 — Abrir a pasta que contém o arquivo no Explorer
Comando (PowerShell tool):
```powershell
Start-Process "explorer.exe" "/select,`"CAMINHO\ABSOLUTO\ARQUIVO.html`""
```
Exemplo aplicado ao mesmo arquivo:
```powershell
Start-Process "explorer.exe" "/select,`"C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\_sessao\entrega.html`""
```
`/select,` abre o Explorer já na pasta certa com o arquivo destacado (melhor que só abrir a pasta, porque o agente confirma visualmente que achou o arquivo certo).

Se o objetivo for só abrir a pasta (sem destacar arquivo):
```powershell
Start-Process "explorer.exe" "CAMINHO\ABSOLUTO\DA\PASTA"
```

## Resposta ao usuário
Depois de rodar os dois passos, informar em 1–2 linhas que o arquivo foi aberto no navegador e a pasta no Explorer, entregando o caminho absoluto em bloco de código (regra de entrega de arquivos do Mestre).
