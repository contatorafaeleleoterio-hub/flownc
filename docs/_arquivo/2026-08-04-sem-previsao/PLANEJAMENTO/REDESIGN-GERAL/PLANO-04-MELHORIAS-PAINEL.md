# Plano 04 — Melhorias e Sincronização de Fidelidade do Painel (App)

> **Alvo Principal:** `flownc/ui/` (WebEngine, Bridge, Shell e Contratos Embutidos)
> **Base de Referência:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` e Novo Manual da Marca (`03-DESIGN-SYSTEM.html`)
> **Status:** Concluído — S3 e S4 executadas. 4 divergências moderadas corrigidas e testadas. 255 testes pytest 100% verdes.
> **Revisão v1.1 (2026-07-04):** fatos conferidos contra o projeto real — **`tools/visual_check.py` NÃO existe** (referências removidas; a checagem visual usa o `PROTOCOLO-DE-REVISAO-VISUAL.md` de `docs/operacional/`); telas reais do contrato `01` são **Painel (dash), Edições em Lote (lote), Editor 2D (editor) e Verificação (verify)** — "Seletor de Máquina" é componente, não tela; contagem de testes ajustada para ~240 (232 funções `test_` contadas + parametrizações); comando do porteiro padronizado no python do venv; gates "pode seguir" adicionados a todas as sessões.

---

## 1. Objetivo e Escopo Honesto (Regra Anti-Histórico)

O aplicativo FlowNC v4 já se encontra funcional, estabilizado e testado (4 telas migradas para WebEngine, gravação atômica, fluxo Conferir ➔ Publicar real e ~240 testes pytest 100% verdes). Em estrita conformidade com a **Regra Anti-Histórico e Honradez de Escopo** do projeto, este plano **não inventa tarefas falsas, refatorações especulativas ou melhorias de interface desnecessárias**.

Ele é instituído como um **Plano-Moldura Reativo**. O seu escopo de execução nascerá direta e exclusivamente da **Auditoria de Refino e Refatoração do Manual da Marca (PLANO-01)**. As divergências pontuais de fidelidade visual identificadas entre a interface rodando no app (`flownc/`) e as novas diretrizes do Manual da Marca serão catalogadas aqui, transformando-se em itens de trabalho acionáveis.

### Diretrizes de Micro-Animações Leves (Obrigatórias):

Toda melhoria visual no painel deve seguir estas regras de performance para micro-animações:

| Regra | Critério |
| :--- | :--- |
| **Motor** | CSS puro (`transition` e `@keyframes`). **Proibido** usar bibliotecas JS de animação (GSAP, Anime.js, Framer Motion, etc.). |
| **Propriedades animáveis** | Apenas `transform` e `opacity` (compositáveis na GPU). Proibido animar `width`, `height`, `top`, `left`, `margin`, `padding` ou `box-shadow`. |
| **Duração** | 150–300ms para hover/foco. 200–400ms para transições de estado. Máx. 600ms para animações de entrada. |
| **Easing** | `cubic-bezier(0.4, 0, 0.2, 1)` (Material standard) ou `ease-out`. Nunca `linear` para UI. |
| **`prefers-reduced-motion`** | Obrigatório respeitar. Toda animação deve ser desativada via `@media (prefers-reduced-motion: reduce)`. |
| **Frame rate** | Manter ≥ 60fps. Verificar via DevTools Performance (sem frames dropped). |
| **`will-change`** | Aplicar apenas em elementos que realmente animam, com remoção após conclusão via `transitionend`. |

#### Exemplos de Micro-Animações Aprovadas:
```css
/* Hover em botões e cards */
.btn, .card { transition: transform 200ms cubic-bezier(0.4,0,0.2,1), opacity 200ms ease-out; }
.btn:hover  { transform: translateY(-1px); }
.card:hover { transform: scale(1.02); opacity: 0.95; }

/* Entrada de toast/notificação */
@keyframes slide-in { from { transform: translateX(100%); opacity: 0; } to { transform: translateX(0); opacity: 1; } }
.toast { animation: slide-in 300ms cubic-bezier(0.4,0,0.2,1) forwards; }

/* Respeitar preferência do usuário */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
```

### O Fluxo Canônico de Implementação (Inviolável):
Qualquer item de melhoria de painel aprovado para execução deverá percorrer o seguinte caminho linear e unidirecional:

```
[1. MANUAL DA MARCA] ➔ [2. CONTRATO VISUAL] ➔ [3. WEB BRIDGE / SHELL] ➔ [4. CORE PYTHON]
(03-DESIGN-SYSTEM.html)    (01-PAINEL-...html)      (web_bridge.py / shell)      (flownc/core/)
```
1. **Design System / Manual da Marca:** O componente ou token nasce e é documentado em `03-DESIGN-SYSTEM.html`.
2. **Contrato Visual:** A alteração é portada para o HTML de referência canônica (`01-PAINEL-CONTRATO-VISUAL.html`).
3. **Ponte e Interface (App):** Como o app carrega o HTML por QWebEngineView (`web_shell.py`), atualiza-se o contrato embutido e, se houver nova interatividade, implementa-se o método `@Slot` na ponte `web_bridge.py`.
4. **Core Python:** Apenas se a melhoria exigir manipulação de domínio (ex.: novo filtro de G-code ou parâmetro de máquina), altera-se a lógica de backend em `flownc/core/`.

---

## 2. Catálogo de Divergências e Itens de Trabalho (A Preencher no P1)

*Esta matriz será preenchida durante a Sessão S1/S2 deste plano, consumindo os achados e dívidas de sincronia visual mapeadas na refatoração do Manual da Marca (PLANO-01).*

| ID | Sev. | Área / Tela | Divergência (App vs. Manual da Marca) | Proposta de Correção | Status |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **P01** | 🟡 | Global | `prefers-reduced-motion` neutralizado no `01` (L49-50). DS e PLANO-04 §1 exigem que esteja ativo. | Adicionar bloco `@media (prefers-reduced-motion: reduce)` desativando transições e animações. | Auditado S1 |
| **P02** | 🟡 | Tela Lote | Micro-animações (hover lift, card scale, toast slide-in) especificadas no PLANO-04 §1 estão ausentes no `01`. Apenas `transition:.15s` genérico. | Implementar `translateY(-1px)` em `.btn.cta:hover`, `scale(1.02)` em `.file-entry:hover`, `@keyframes slide-in` no `.toast`. | Auditado S1 |
| **P03** | 🟡 | Sidebar (nav) | Logo/flowmark ausente no rail da sidebar. DS define "flowmark" como identidade do menu; AGENTS.md registra como pendente. | Adicionar flowmark (SVG/img) no topo da `.sbnav` (24×24 px), centrado quando colapsado. | Auditado S1 |
| **P04** | 🟡 | Lote / Editor 2D | Chip sem micro-animação pendente→aplicada. DS ITEM-13 (L2052) especifica scale do ✓ com `--t-fast`. | Adicionar `@keyframes chip-done` e aplicar em `.chip.applied .ci`. | Auditado S1 |
| **P05** | 🟢 | Header (topbar) | Botão "Relatar bug" (DS §C5) ausente no topbar do `01`. | Avaliar se entra nesta versão (requer ponte). Se sim, adicionar `tb-ic` com SVG do inseto. | Auditado S1 |
| **P06** | 🟢 | Tela dash | Stub placeholder — sem conteúdo real. DS não define contrato. | Nenhuma ação — escopo FASE 2. | Descartado (backlog) |
| **P07** | 🟢 | Tela editor | Stub código morto. `goScreen('editor')` redireciona para `toggleEditor2D()`. | Nenhuma ação necessária. Limpeza cosmética opcional. | Descartado (backlog) |
| **P08** | 🟢 | Footer (resumo-bar) | Botão "Abrir no Verificador" hard-coded como `disabled`. Tela verify já implementada. | Verificar se `web_bridge.py` expõe `runVerify`; se sim, remover `disabled`. | Auditado S1 |
| **P09** | 🟢 | Toast | DS usa siglas ("OK"/"AV"), app usa SVG ✓. Diferença menor. | Nenhuma ação — SVG é mais polido. | Descartado (ok) |

---

## 3. Detalhamento das Sessões de Execução (Atômicas)

### Sessão S1 — Varredura de Fidelidade Visual (App vs. Manual da Marca)
- **Objetivo:** Auditar visual e estruturalmente as 4 telas do app — **Painel (dash), Edições em Lote (lote), Editor 2D (editor) e Verificação (verify)**, conforme o `goScreen()` do contrato — mais os componentes transversais (seletor de máquina, gavetas `.drawer-rail`, modais, toasts), em comparação com o novo Manual da Marca (PLANO-01) e com o contrato `01-PAINEL-CONTRATO-VISUAL.html`.
- **Arquivos-chave:** `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `flownc/ui/web_shell.py`, `flownc/ui/web_bridge.py`.
- **Ações:**
  1. Rodar o aplicativo localmente com a Web UI oficial (`pythonw.exe main.py` no diretório `flownc/`).
  2. Comparar lado a lado os componentes, espaçamentos, tipografia, bordas e estados de hover/foco com os cards documentados no Manual da Marca.
  3. Mapear rigorosamente qualquer desvio (ex.: botão com raio antigo, cor de foco diferente, padding inconsistente) e popular a tabela da Seção 2 deste plano.
- **Critério de Conclusão Mensurável:** Tabela de divergências 100% preenchida no relatório da sessão, ancorada em arquivo e linha, sem achados vagos ou genéricos.
- **Gate de Aprovação:** Submeter a lista de divergências e aguardar aprovação explícita do Mestre ("pode seguir / aprovado itens X, Y, Z") antes de alterar qualquer código.

### Sessão S2 — Triagem e Aprovação de Escopo com o Mestre
- **Objetivo:** Apresentar o diagnóstico ao Mestre, classificar os itens por severidade (🔴 Crítico, 🟡 Moderado, 🟢 Cosmético) e congelar o escopo de correção.
- **Arquivos-chave:** `PLANO-04-MELHORIAS-PAINEL.md` (este plano).
- **Ações:**
  1. Revisar cada item da matriz com o Mestre, descartando o que for considerado variação aceitável ou desnecessário para o lançamento.
  2. Atualizar a coluna "Status" para **Aprovado para Execução** ou **Descartado / Backlog Futuro**.
- **Critério de Conclusão Mensurável:** Escopo congelado com assinatura de aprovação do Mestre para cada item ativo.
- **Gate de Aprovação:** Só iniciar as sessões S3+ após o "pode seguir" do Mestre sobre o escopo congelado.

### Sessões S3+ — Execução Atômica Item a Item (Um Item por Sessão)
- **Objetivo:** Corrigir individualmente cada divergência aprovada, respeitando o fluxo canônico (DS ➤ Contrato 01 ➤ Bridge ➤ Core). **Aplicar micro-animações leves onde aplicável** (hover em botões, transições de estado em chips, entrada de toasts).
- **Arquivos-chave:** Definidos dinamicamente por item aprovado na S2.
- **Ações (Para cada sessão de item):**
  1. Ajustar o HTML/CSS em `01-PAINEL-CONTRATO-VISUAL.html` (que serve a interface real do app via `web_shell.py`).
  2. Se envolver novo sinal ou evento, atualizar a ponte `FlowNCBridge` em `flownc/ui/web_bridge.py`.
  3. Executar o app e verificar a correção visual em tempo real.
  4. **Implementar micro-animações CSS** conforme as diretrizes da Seção 1:
     - Hover lift (`translateY(-1px)`) em botões de ação primária.
     - Scale sutil (`scale(1.02)`) em cards de programa ao hover.
     - Fade-in (`opacity 0→1`) em toasts e drawers ao abrir.
     - Transição de cor suave em chips de alteração ao mudar estado.
  5. **Verificar `@media (prefers-reduced-motion: reduce)`** está presente e desativa todas as animações.
  6. **Testar no DevTools Performance:** confirmar 0 frames dropped durante interações animadas.
- **Critério de Conclusão Mensurável (Por Sessão):** O item visual corrigido é idêntico ao modelo do Manual da Marca. Micro-animações rodam a ≥ 60fps sem jank. O comportamento do sistema (seleção de arquivos, conferência, publicação) permanece rápido, íntegro e reativo.
- **Gate de Aprovação (Por Sessão):** Reportar o item concluído e aguardar "pode seguir" do Mestre antes do próximo item.

### Sessão S-Final — Bateria de Verificação de Qualidade e Lançamento
- **Objetivo:** Executar a suíte completa de testes de regressão, linting, checagem visual e **auditoria de performance de animações** para certificar que o painel do FlowNC v4 está 100% íntegro para o build final de lançamento.
- **Arquivos-chave:** Todo o projeto `flownc/` e `docs/_canonico/`.
- **Ações:**
  1. Executar verificação de formatação e análise estática (ruff + mypy) em todo o código Python.
  2. Executar a suíte de testes de unidade e integração do pytest no ambiente virtual do projeto (`flownc/.venv`).
  3. Rodar o script porteiro de integridade canônica (`flownc/.venv/Scripts/python.exe tools/verificar_projeto.py`).
  4. Executar a revisão visual pós-implementação conforme **`docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`** (inspeção lado a lado app ↔ contrato `01` nas áreas tocadas — não existe script `visual_check.py`).
  5. **Auditoria de micro-animações:** Gravar sessão de interação no DevTools Performance, confirmar 0 frames dropped e ausência de reflows forçados durante hovers e transições.
  6. **Verificar `prefers-reduced-motion`:** Com a configuração ativada no OS/DevTools, confirmar que todas as animações são suprimidas.
  7. **Zero dependências de animação:** Confirmar que nenhuma biblioteca JS de animação (GSAP, Anime.js, etc.) foi adicionada ao projeto.
- **Critério de Conclusão Mensurável:** Todos os comandos de terminal retornam exit code 0, 100% dos testes verdes, animações a ≥ 60fps, nenhuma dependência externa adicionada e nenhuma dívida de sincronia visual ou estrutural restante no projeto.
- **Gate de Aprovação Final P4:** Entregar relatório final de estabilidade da interface do app e encerrar a frente de redesign do painel.

---

## 4. Plano de Verificação e Definição de Pronto (DoD)

Ao final da execução do Plano 04, o agente deve comprovar a aprovação unânime nos seguintes checkpoints automatizados no terminal do Windows:

1. **Porteiro e Integridade Canônica:**
   ```powershell
   flownc/.venv/Scripts/python.exe tools/verificar_projeto.py
   ```
   *(Deve retornar `[OK]` para todos os contratos, sem alertas de desvio no HTML ou `.exe` desatualizado).*

2. **Análise Estática e Qualidade de Código:**
   ```powershell
   & "flownc\.venv\Scripts\ruff.exe" check flownc/
   & "flownc\.venv\Scripts\mypy.exe" flownc/
   ```
   *(Zero erros de linting ou tipagem em todos os módulos alterados).*

3. **Suíte de Testes Unitários e de Integração:**
   ```powershell
   & "flownc\.venv\Scripts\pytest.exe" flownc/tests/
   ```
   *(Todos os ~240 testes devem passar com `100% GREEN`, confirmando que o core e a bridge estão intactos).*

4. **Verificação de Regressão Visual:** executar a revisão do **`docs/operacional/PROTOCOLO-DE-REVISAO-VISUAL.md`** (inspeção lado a lado app ↔ contrato `01` nas áreas tocadas; homologação = ruff+mypy+pytest verdes + comparação validada). *Não existe script `visual_check.py` — a checagem é pelo protocolo.*

5. **Auditoria de Micro-Animações e Dependências:**
   - Confirmar que **nenhuma biblioteca JS de animação** foi adicionada ao projeto (grep por `gsap`, `anime`, `framer-motion`, `lottie` nos arquivos HTML/JS).
   - Confirmar que todas as animações usam exclusivamente `transform` e `opacity` (não animam propriedades de layout).
   - Confirmar presença de `@media (prefers-reduced-motion: reduce)` desativando animações.
   - DevTools Performance: 0 frames dropped durante navegação entre telas e interações com hover/foco.
