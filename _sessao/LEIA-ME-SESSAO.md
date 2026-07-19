# Mesa de Trabalho Isolada (`_sessao/`) — Regra de Ouro

> **★ ÁREA ISOLADA DE EXECUÇÃO E ENTREGA INTERATIVA.**
> Esta pasta (`_sessao/`) é a **mesa de trabalho ativa** do agente e do Mestre. Durante qualquer sessão de melhoria, planejamento, auditoria, refatoração ou nova feature, os arquivos propostos, cópias de trabalho e relatórios parciais vivem **aqui dentro** — sem sujar a raiz do projeto nem espalhar arquivos temporários.

---

## 1. Como Funciona a Mesa de Trabalho
1. **Início da Sessão / Mudança:**
   - Se o Mestre pede para alterar um arquivo canônico (`docs/_canonico/...`) ou planejar uma nova estrutura, o agente **faz uma cópia para `_sessao/`** e realiza todas as edições no rascunho da mesa de trabalho.
   - Os logs, scripts de teste de rascunho e HTMLs de preview gerados nessa sessão específica ficam nesta pasta.

2. **O Painel de Entrega Interativo (`_sessao/entrega.html`):**
   - No início da sessão (ou ao final de cada etapa importante), o agente atualiza o arquivo **`_sessao/entrega.html`** (copiado de `docs/_canonico/11-ENTREGA-INTERATIVA.html`).
   - O Mestre pode deixar a aba `file:///C:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/_sessao/entrega.html` **sempre aberta** em seu navegador Chrome/Edge.
   - Quando o agente avisar no chat que concluiu a tarefa, basta dar **F5 (Atualizar)** no navegador para ver o painel interativo com os novos arquivos entregues, botões de 1 clique (`Explorer`, `Bloco de Notas`, `Navegador`) e comandos de teste prontos!

3. **Economia Máxima de Tokens (Injeção via JSON):**
   - Para não desperdiçar milhares de tokens gerando HTML/CSS a cada resposta no chat ou no arquivo, o canônico `11-ENTREGA-INTERATIVA.html` (v2) já possui todo o visual embutido — tokens oficiais do Design System, tema escuro padrão + botão "◐ Tema" pro claro.
   - O agente apenas edita o bloco `<script id="entrega-data" type="application/json">` no topo de `_sessao/entrega.html`. No v2 o JSON é uma lista de **blocos tipados** (resumo, decisões, métricas, plano, antes/depois, código, arquivos, QA, próximos passos — schema no comentário do próprio canônico). O JavaScript desenha tudo sozinho.

4. **Decisões clicáveis (novidade do v2):**
   - Quando o agente precisa de decisões do Mestre, elas aparecem no painel como **controles clicáveis**: botão liga/desliga para sim/não, botões de opção (A/B/C), slider para escala de valores, caixinhas para múltipla escolha — cada uma com campo de observação opcional e a recomendação do agente marcada com ★.
   - A barra fixa no rodapé mostra o progresso ("2 de 4 decisões respondidas"). Ao terminar, clique em **"📋 Copiar respostas"** e **cole no chat do agente** — é assim que as escolhas voltam pra ele. As respostas ficam salvas no navegador (F5 não apaga).

---

## 2. Botões de 1 Clique e Protocolo Windows (`flownc-cmd://`)
Ao clicar nos cartões do painel `_sessao/entrega.html`:
- **🌐 Abrir no Navegador:** Abre na hora páginas HTML, previews do Cloudflare ou links web em nova aba.
- **📂 Abrir no Explorer (`/select`):** Copia o comando exacto (`explorer /select,"C:\caminho\arquivo"`) para o clipboard e tenta disparar o protocolo nativo.
- **📝 Abrir no Bloco de Notas:** Copia `notepad "C:\caminho\arquivo.md"` e abre instantaneamente se o protocolo estiver instalado.

> **Instalação Única do Protocolo (Opcional, mas muito recomendada):**
> Para que os botões `Explorer` e `Bloco de Notas` abram **diretamente com 1 clique** no Windows sem precisar de `Win+R`, basta rodar uma única vez o script PowerShell:
> ```powershell
> powershell -ExecutionPolicy Bypass -File scripts/instalar_protocolo_entrega.ps1
> ```

---

## 3. Fim de Sessão / Ciclo de Limpeza e Arquivamento
Quando o Mestre aprova a entrega e comanda o **fim da sessão** ou arquivamento:
1. Os arquivos consolidados e aprovados que estavam na mesa de trabalho (`_sessao/`) são movidos/promovidos para os seus destinos oficiais (`flownc/`, `site/` ou `docs/_canonico/`).
2. O arquivo `_sessao/entrega.html` é movido e renomeado para o histórico permanente:
   `docs/entregas_realizadas/YYYY-MM-DD-nome-da-tarefa.html`
3. A pasta `_sessao/` é resetada para o estado limpo (apenas este `LEIA-ME-SESSAO.md` e um `entrega.html` zerado/idle), pronta para a próxima missão.
