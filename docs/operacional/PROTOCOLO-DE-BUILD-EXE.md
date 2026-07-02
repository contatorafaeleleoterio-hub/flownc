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

**5) Conferência pós-build (obrigatória).** Confirmar que o HTML embutido = o atual:
- `flownc\dist\FlowNC\_internal\docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html` tem o **mesmo número de linhas** do contrato fonte.
- A data do `FlowNC.exe` é de **agora**.
O `verificar_projeto.py` também checa isso ao final.

**6) Entregar o caminho.** Informar ao Mestre **somente** o caminho do passo 0, em bloco de código.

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
