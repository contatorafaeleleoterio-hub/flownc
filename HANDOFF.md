# Handoff — FlowNC — 2026-07-11 (Sessão: Experimento Explorador + Área de Trabalho — Rodada 2 Concluída)

Status: frente EXPERIMENTO-EXPLORER ativa — mockup rodada 2 (**Todas as 4 Sessões concluídas**). (Frente REFATORACAO-PAGINA-VENDAS em paralelo, ver rodapé.)

Feito nesta sessão:
- **Mockup funcional (Rodada 2 — Sessão 4 concluída)** em `docs/experimento-explorer/01-MOCKUP-EXPLORER.html`:
  - Item 4.1 (`B2/B6` Rótulos e Nomes Claros): Rótulos curtos (`Configurar`, `Editor`, `Adicionar pasta`, `Calc.`, `Tabelas`) visíveis em caráter permanente sob os ícones do trilho lateral em ambas as telas, eliminando adivinhação. Abas do painel oficializadas como **"Setup | Por código"**.
  - Item 4.2 (`B8` Favoritos e Recentes): Botão de estrela (`⭐`) adicionado na barra de caminho do Explorador (`#fx-crumb`) para favoritar/desfavoritar pastas na hora. Barra de navegação lateral dividida nos blocos **"Pastas recentes 🕒"** (3 itens) e **"Programas recentes 🕒"** (3 itens) além dos **"Favoritos ⭐"**.
  - Item 4.3 (`A6` Relatório com 2 Saídas): O modal de relatório final de execução bem-sucedida (`#modal-report`) agora apresenta duas saídas explícitas e sem automação surpresa: *"Limpar concluídos da área"* (que remove apenas os arquivos validados da Área de Lote) ou *"Voltar ao Explorador"* (que preserva a lista e retorna à tela de navegação).
  - Item 4.4 (`B7` Compactação ≤1366px): Regra CSS e sincronização JS adicionadas para que, ao abrir qualquer gaveta (`#side-panel`, `#fx-drawer`, `#cfg-drawer`) em telas `max-width: 1366px` (monitor de 17" padrão de chão de fábrica), as colunas *Modificado* e *Tamanho* sejam ocultadas automaticamente para liberar espaço para o G-code e os nomes dos programas.

- **Ajuste fino visual (solicitado pelo usuário em 11/07):** Removido o ícone/marca de velocidade (`.sbnav__brand` / `marca_velocidade.png`) do topo do menu lateral (`#sbnav`) tanto em `01-MOCKUP-EXPLORER.html` quanto em `01-PAINEL-CONTRATO-VISUAL.html`, eliminando a redundância visual com o logo já presente na barra superior (`.topbar`). O padding superior do menu foi ajustado para `var(--sp-14)` para perfeito respiro do primeiro item (`Painel`).

Onde parou: Todas as 4 Sessões do `PLANO-EXECUCAO-MOCKUP-RODADA-2.md` foram 100% concluídas e verificadas no `01-MOCKUP-EXPLORER.html`.
Próximo passo: Apresentar o protótipo Rodada 2 completo ao Mestre para validação visual/interativa (ou iniciar a portabilidade incremental para o app real em `flownc/ui/` via QWebEngine, conforme decisão do usuário).
Blockers: nenhum.
Arquivos tocados: `docs/experimento-explorer/01-MOCKUP-EXPLORER.html`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-2.md`, `HANDOFF.md`.

Frente paralela — REFATORACAO-PAGINA-VENDAS (estado de 10/07): página Storytelling única em `site/v3/` com copy Cenário 1 aprovada e imagens no acervo; próximo = curadoria das imagens → ligar no index (corrigir hero) → QA → publicar da raiz `site/`. Retomar com "continuar" lendo `docs/operacional/CONTEXTO-SESSAO-2026-07-10-PIPELINES.md`.

Retomar esta frente com: "continuar" (ver `docs/experimento-explorer/PLANO-EXECUCAO-MOCKUP-RODADA-2.md`).
