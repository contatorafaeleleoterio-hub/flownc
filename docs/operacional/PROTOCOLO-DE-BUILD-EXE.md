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

## 0.1 REGRA VINCULANTE — versão sobe a cada commit que afeta o app
Toda alteração commitada que toque `flownc/` ou o contrato visual `01-PAINEL-CONTRATO-VISUAL.html` **deve subir a versão +1 no patch** (ex.: `4.0.1-beta` → `4.0.2-beta`). Fonte única = `flownc/core/beta_guard.py` (`VERSION`). Commit de doc/marketing puro não bumpa. O `verificar_projeto.py` **bloqueia o build** (ERRO) se a versão não subiu desde o último commit que mexeu no app — por isso, **bumpe a `VERSION` antes de commitar a mudança** (ideal: bump + mudança no mesmo commit). O nome do release/zip (`v4.0.1-beta` / `FlowNC-Beta-4.0.1.zip`) **pode ficar estável** para não quebrar URLs do site; só renomeie o release conscientemente (ver §7, último parágrafo).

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

> **⚠️ Armadilha do PowerShell (08/07/2026):** o `build_exe.ps1` tem `$ErrorActionPreference="Stop"` e o PowerShell 5.1 trata as linhas `INFO:` que o PyInstaller manda para o stderr como **erro terminante** → o script aborta logo na primeira linha, sem buildar. Se cair nisso, rodar o PyInstaller direto pelo **Bash** (que não embrulha o stderr):
> ```
> cd flownc
> ./.venv/Scripts/python.exe -m PyInstaller --noconfirm --distpath ./dist --workpath ./build ./FlowNC.spec
> ```
> Obs.: `-ExecutionPolicy Bypass` é bloqueado pelo classificador de segurança — não usar; rodar o `.ps1` direto ou o PyInstaller pelo Bash.
>
> **⚠️ Armadilha do `cd flownc` no Bash (14/07/2026):** buildar pelo Bash exige `cd flownc`, e esse diretório **fica preso** nas chamadas Bash seguintes. Como o hook `guard_bash.py` é procurado em `.claude/hooks/` **relativo à raiz do projeto**, qualquer comando Bash posterior falha com "can't open file ...\flownc\.claude\hooks\guard_bash.py". **Solução:** depois do build, faça a **cópia dos presets e todas as conferências pelo PowerShell** (cujo cwd fica na raiz), não pelo Bash. Copiar os presets pelo PowerShell:
> ```
> $B="C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc"
> Copy-Item "$B\flownc\data" "$B\flownc\dist\FlowNC\data" -Recurse -Force
> Copy-Item "$B\flownc\PORTATIL_LEIA-ME.txt" "$B\flownc\dist\FlowNC\LEIA-ME.txt" -Force
> ```

**5) Conferência pós-build (obrigatória).** Confirmar que o HTML embutido = o atual:
- `flownc\dist\FlowNC\_internal\docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html` tem o **mesmo número de linhas** do contrato fonte.
- A data do `FlowNC.exe` é de **agora**.

> **Conte pelo mesmo lado.** `wc -l` (Bash) e `Measure-Object -Line` (PowerShell) contam linhas de forma diferente (última linha sem `\n`), então comparar fonte-Bash com embutido-PowerShell dá falso "divergente". Meça os dois com a **mesma ferramenta**, ou — mais simples — **confie no `verificar_projeto.py`**, que faz a comparação canônica ao final. É o número dele que vale.

**6) Entregar o caminho.** Informar ao Mestre **somente** o caminho do passo 0, em bloco de código.

**7) Publicação (se for versão de entrega).** Gerar o `.exe` **não** atualiza o que as pessoas baixam do site. O site aponta para o **GitHub Releases** (repo `contatorafaeleleoterio-hub/flownc`). Sequência testada (14/07/2026), toda em **PowerShell**:

1. **Zipar** a pasta `flownc\dist\FlowNC` inteira, com **a própria pasta `FlowNC/` como raiz do zip** e o **mesmo nome que o site espera** (`FlowNC-Beta-4.0.1.zip`). O zip vai no **`%TEMP%`** (nunca dentro de `flownc\dist`, senão entra no próprio pacote):
   ```
   $zip="$env:TEMP\FlowNC-Beta-4.0.1.zip"
   if (Test-Path $zip) { Remove-Item $zip -Force }
   Compress-Archive -Path flownc\dist\FlowNC -DestinationPath $zip
   ```
   Confira o tamanho: deve dar **~213 MB**. Muito menor = build incompleto (presets não copiados).
2. **Subir** substituindo o asset **mantendo o nome** (assim nenhuma URL do site muda). Upload leva alguns minutos; sem saída = sucesso:
   ```
   gh release upload v4.0.1-beta $zip --clobber -R contatorafaeleleoterio-hub/flownc
   ```
3. **Conferir** que o asset foi trocado (data/tamanho novos):
   ```
   gh release view v4.0.1-beta -R contatorafaeleleoterio-hub/flownc --json assets
   ```
4. **Limpar** o zip temporário (não deixar 213 MB no `%TEMP%`):
   ```
   Remove-Item $zip -Force
   ```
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
