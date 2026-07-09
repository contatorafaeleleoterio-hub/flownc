# PROTOCOLO — Atualizar o .exe e manter o projeto limpo
> Gatilho: o Mestre diz **"atualizar o exe"**, **"gerar o exe"**, **"buildar"** ou **"empacotar"**.
> Objetivo: nunca mais entregar uma versão errada nem deixar duplicatas. **Local único de entrega.**

---

## 0. REGRA DE OURO — local único do .exe
**O único local válido de entrega é:**
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC\
```
- **Proibido** gerar/copiar `.exe` em qualquer outro lugar (nada de `dist\` na raiz, `dist-onefile\`, cópias soltas).
- O script `flownc\build_exe.ps1` já entrega exatamente aí. **Não** mudar o destino, **não** copiar pra outro lugar "por garantia".
- Distribuição (pen drive, etc.) é sempre uma **cópia da pasta `flownc\dist\FlowNC` inteira**, feita na hora, e não um segundo build.

---

## 1. PASSO A PASSO (execução do build)

**1) Verificação prévia (camada de proteção).** Rodar:
```
flownc\.venv\Scripts\python.exe tools\verificar_projeto.py
```
Tem de passar SEM erros. Ele bloqueia o build se houver: duplicata de `dist`, contrato não-commitado divergente, ou documento de plano vencido. Se acusar algo, **resolver antes** (ou pedir decisão ao Mestre).

**2) Garantir a fonte correta.** O contrato `docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html` precisa estar **commitado** (sem `M` no `git status`). Build sempre a partir de código commitado — nunca de arquivo solto. *(Foi exatamente isso que causou o incidente de 30/06.)*

**3) Limpar a pasta de saída.** Apagar `flownc\dist` antes de gerar, pra não misturar restos.

**4) Buildar.** Rodar:
```
flownc\build_exe.ps1
```
Aguardar "Build complete!". Avisos amarelos do PyInstaller sobre plugin QML inexistente são inofensivos.

> **⚠️ Armadilha do PowerShell (08/07/2026):** o `build_exe.ps1` tem `$ErrorActionPreference="Stop"` e o PowerShell 5.1 trata as linhas `INFO:` que o PyInstaller manda para o stderr como **erro terminante** → o script aborta logo na primeira linha, sem buildar. Se cair nisso, rodar o PyInstaller direto pelo **Bash** (que não embrulha o stderr) e depois copiar os presets à mão:
> ```
> cd flownc
> ./.venv/Scripts/python.exe -m PyInstaller --noconfirm --distpath ./dist --workpath ./build ./FlowNC.spec
> cp -rf ./data ./dist/FlowNC/data
> cp -f ./PORTATIL_LEIA-ME.txt ./dist/FlowNC/LEIA-ME.txt
> ```
> Obs.: `-ExecutionPolicy Bypass` é bloqueado pelo classificador de segurança — não usar; rodar o `.ps1` direto ou o PyInstaller pelo Bash.

**5) Conferência pós-build (obrigatória).** Confirmar que o HTML embutido = o atual:
- `flownc\dist\FlowNC\_internal\docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html` tem o **mesmo número de linhas** do contrato fonte.
- A data do `FlowNC.exe` é de **agora**.
O `verificar_projeto.py` também checa isso ao final.

**6) Entregar o caminho.** Informar ao Mestre **somente** o caminho do passo 0, em bloco de código.

**7) Publicação (se for versão de entrega).** Gerar o `.exe` **não** atualiza o que as pessoas baixam do site. O site aponta para o **GitHub Releases** (repo `contatorafaeleleoterio-hub/flownc`). Passos:
- Zipar a pasta `flownc\dist\FlowNC` inteira, com **a própria pasta `FlowNC/` como raiz do zip** e o **mesmo nome de arquivo que o site espera** (`FlowNC-Beta-4.0.1.zip`). Gerar num local temporário, não dentro de `flownc\dist`. Ex. (PowerShell): `Compress-Archive -Path flownc\dist\FlowNC -DestinationPath <tmp>\FlowNC-Beta-4.0.1.zip`.
- Substituir o asset na release existente **mantendo o nome** (assim nenhuma URL do site muda):
  ```
  gh release upload v4.0.1-beta <tmp>\FlowNC-Beta-4.0.1.zip --clobber -R contatorafaeleleoterio-hub/flownc
  ```
  Conferir com `gh release view v4.0.1-beta -R contatorafaeleleoterio-hub/flownc` (data/tamanho novos). O `.zip` tem ~213 MB — upload leva alguns minutos.
- Só bumpar versão (ex.: `v4.0.2-beta`) se quiser histórico limpo — aí é preciso atualizar as URLs de download em `site/mobile.html`, `site/js/mobile.js`, `site/js/script.js` e `site/functions/api/lead.js` e **redeployar o site** (ver `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`).

Sem esse passo, o site continua distribuindo a versão antiga — **avisar o Mestre explicitamente** quando o build ficar pronto sem publicação. **Lembrete:** o download no site só dispara **depois** do cadastro de e-mail; se o download "não funciona", o problema costuma ser a Function de leads, não o Release — ver o protocolo de deploy do site.

---

## 1.1 REGRA AUTOMÁTICA — quando sugerir novo build (sem o Mestre pedir)
O `tools\verificar_projeto.py` agora tem o check **".exe desatualizado"**: ele compara a data do `FlowNC.exe` com os commits que tocaram `flownc\` ou o contrato visual depois do build.
- **Contrato visual tocado** após o build, ou **≥3 commits** em `flownc\` → o script AVISA sugerindo gerar novo `.exe` + publicar no Releases.
- 1–2 commits → aviso leve ("acumule o ciclo e builde ao fechar o pacote").

**Dever do agente:** rodar `verificar_projeto.py` ao fim de cada ciclo de alterações e no fim de sessão (já previsto no §2.1). Se o check acusar ".exe desatualizado", **sugerir o build ao Mestre na hora** — não esperar ele lembrar. Cadência recomendada: buildar ao fechar um pacote de mudanças que valha entregar, nunca a cada arquivo; publicar no Releases só em versão estável para o usuário final.

---

## 2. Limpeza e organização a cada ciclo

### 2.1 Fim de cada ciclo de alterações/correções
Ao terminar um conjunto de mudanças (não a cada arquivo — a cada "ciclo" entregue), rodar a verificação e revisar a documentação afetada:
- Atualizar `HANDOFF.md` e consolidar o duradouro em `docs\_canonico\02-CONTEXTO-FLOWNC.md`.
- Conferir se algum doc ficou desatualizado pela mudança e corrigir.
- Rodar `tools\verificar_projeto.py` — ele é a **camada de notificação**: lista pendências de organização.

### 2.2 Documentos de plano têm prazo de validade
Todo documento de **plano/ação executado** (ex.: `PLANO-DE-ACAO-LANCAMENTO.md`, itens em `docs\PLANEJAMENTO\`) recebe no topo a linha:
```
Remover até: AAAA-MM-DD   (padrão: 14 dias após concluído)
```
- Quando o plano é **concluído**, marcar `Status: CONCLUÍDO` e definir o `Remover até`.
- Vencido o prazo, o doc é **movido** (nunca apagado) para `docs\_arquivo\AAAA-MM-DD\` com `git mv`.
- O `verificar_projeto.py` **avisa** quando há plano concluído vencido aguardando arquivamento.

### 2.3 O que nunca é mexido
Canônicos (`docs\_canonico\`), guias vivos (`docs\operacional\`), `PLAN.md`, `HANDOFF.md`, código (`flownc\`). Só planos executados e artefatos de build entram nessa rotina.

---

## 3. Resumo de uma linha
Build só do código commitado → único destino `flownc\dist\FlowNC` → confere HTML embutido → `verificar_projeto.py` guarda a porta → planos concluídos têm prazo e vão pro arquivo.
