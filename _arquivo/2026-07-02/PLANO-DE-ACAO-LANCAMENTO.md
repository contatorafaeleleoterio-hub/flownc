# Plano de Ação — Lançamento FlowNC
> Gerado em 30/06/2026 após investigação da queixa "o .exe retrocedeu funções e continua lento".

## TL;DR (resumo em 3 linhas)
Nada foi perdido. As funções (pesquisa, cores por família, limpar edições, etc.) **estão todas no contrato e no app**. O que aconteceu: foi rodado um **.exe antigo** (de 28/06, anterior à refatoração), que naturalmente não tem nada disso. O .exe novo e correto está em `flownc\dist\FlowNC\`.

---

## 1. O que a investigação encontrou (com prova)

### 1.1 A "regressão" foi um .exe velho, não perda de código
Existem dois executáveis com o mesmo nome em pastas diferentes:

| Pasta | Data | Contrato embutido | Tem as funções? |
|---|---|---|---|
| `dist\FlowNC\` (raiz do projeto) | **28/06 18:19** | 2676 linhas (velho) | ❌ sem pesquisa, sem "Limpar edições", sem virtualização |
| `flownc\dist\FlowNC\` (correto) | **30/06 10:44** | 3548 linhas (atual) | ✅ tudo presente |

O `.exe` da **raiz** é de **antes** do commit da refatoração (`d0474ee`). Rodar ele mostra o app como era há vários dias — daí a sensação de que "tudo voltou atrás". O código-fonte e o contrato **não regrediram** (confirmado: o diff só contém a virtualização que adicionei; nenhuma função foi removida).

### 1.2 A lentidão que você sentiu era do .exe velho
Como o .exe testado era o de 28/06, ele **não tinha** a virtualização do editor. Ou seja: a correção de performance ainda **não foi testada por você**. No teste automatizado, o editor caiu de **167 ms → 11 ms** e parou de crescer com o tamanho do arquivo.

### 1.3 Os 9 itens do plano: confirmados implementados
Verifiquei item a item no código (não só no HANDOFF). **Suíte: 232 testes verdes.**

| Item | O que é | Prova no código |
|---|---|---|
| 01 — Performance | Editor abre rápido | virtualização `_paintEditorWindow` + cache `_read_cache` + leitura preguiçosa `no_escopo` |
| 02 — Bug de seleção | Marcar programa | `selectProgram()` na ponte |
| 03 — Reset pós-execução | Limpa edições após publicar | `publish()` → `_reset_edits()` |
| 04 — Limpar edições | Botão manual | `clearEdits()` + botão "Limpar edições" |
| 05 — Selo "Editado" | Marca visual | `badge warn` / "editado" |
| 06 — Modelos salvos | Salvar/carregar modelo | `models_store.py` + `saveModels()` |
| 07 — Config inicial | 5 máquinas padrão | `DEFAULT_MACHINES` (MAQ-01..05, fanuc) |
| 08 — Seletor de comando | Dialeto por máquina | `setMachineCommand()` (fanuc/siemens/haas/mazak) |
| 09 — Menu do usuário | Avatar + "Convidado" | `sbnav__avatar` + "Convidado" |

---

## 2. Plano de ação (ordem de execução)

### Passo 1 — Eliminar a confusão dos .exe duplicados  ⚠️ fazer primeiro
- Apagar a pasta antiga `dist\FlowNC\` (raiz) e o `flownc\dist-onefile\` (12/06), que só causam confusão.
- Manter **apenas** `flownc\dist\FlowNC\` como build oficial.
- Conferir se algum atalho/pen drive aponta pro caminho velho e atualizar.
- *Depende de aprovação do Mestre (apagar artefatos).* 

### Passo 2 — Testar o .exe correto
Rodar `FlowNC.exe` desta pasta:
```
C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC
```
Conferir: (a) abrir editor em programa grande = instantâneo; (b) pesquisa de programas; (c) cores por família no editor; (d) "Limpar edições"; (e) menu lateral com "Convidado". **Reportar o que ainda parecer lento ou errado.**

### Passo 3 — Se ainda houver lentidão, identificar onde
A virtualização resolveu o editor. Se sobrar lentidão, é em outro ponto não atacado nesta rodada:
- **Abertura do app** (motor de tela QWebEngine no .exe) — é o tempo de cold start; tem mitigação (splash/preload), avaliar se incomoda.
- **Clique na lista com muitos programas** — cada clique reenvia o estado inteiro (~120 KB) e redesenha a lista toda (Passo 4 do plano de performance, ainda não feito).
Decidir com o Mestre se entra antes do lançamento ou vira melhoria pós-lançamento.

### Passo 4 — Commit do estado correto
Hoje o contrato está modificado e **não commitado** (a virtualização). Commitar para fixar a versão boa e nunca mais correr risco de build a partir de arquivo solto. *(No "encerrar sessão".)*

### Passo 5 — Empacotamento final + documentação de lançamento
Rebuild limpo a partir do contrato commitado, atualizar `HISTORICO-VERSOES.md` e o material de lançamento.

---

## 3. Pendências / riscos para o lançamento
- **Build a partir de arquivo não-commitado** (risco de divergência) → resolver no Passo 4.
- **Passo 4 do plano de performance** (lista + estado por clique) ainda em aberto — só vira problema em pastas muito grandes.
- **Cold start do QWebEngine** no .exe — inerente à tecnologia; mitigável, não eliminável.

## 4. Conclusão
O app **não regrediu** e os 9 itens **estão prontos** (232 testes verdes). O incidente foi de **versão de arquivo executável**, não de código. Caminho para lançar: limpar os .exe duplicados, testar o build correto, decidir sobre as otimizações restantes e fechar o empacotamento.
