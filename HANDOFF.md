# Handoff

etapa_concluida: relatorio-bugs-ui + plano-redesenho-gavetas (planejado, aguardando execucao)
proximo_comando: executar etapa 1 do plano (animacoes: ligar no Windows + neutralizar prefers-reduced-motion no HTML)
status: pronto

## Resumo da sessão (27/06/2026)
Mestre testou o app e pediu varredura de bugs + correção de detalhes de interação. **Descoberta-chave:**
a UI REAL hoje é o HTML canônico `01-PAINEL-CONTRATO-VISUAL.html` carregado no QWebEngineView via
`flownc/ui/web_shell.py` (padrão do `main.py`; a Qt nativa em `ui/screens/` é fallback só com
`FLOWNC_WEB_UI=0`). Logo, corrigir UI = editar o contrato canônico. Backend via `flowNCBridge`
(`flownc/ui/web_bridge.py`). Plano completo salvo em
`C:\Users\USUARIO\.claude\plans\seguinte-preciso-que-voc-logical-rose.md`.

## Bugs identificados (relatório)
- B1 "Salvar modelo" usa `prompt()` nativo (`...html:1320`) → trocar por modal do DS.
- B2 Barra do Executar não enche: `executeAll` ramo bridge seta width 100% e `publish()` síncrono fecha
  o modal na hora (`...html:1696-1709`). Decidido: animação garantida ~700ms.
- B3 Animações sumiram: `MinAnimate=0` no Windows do Mestre + regra `prefers-reduced-motion` (`...html:48`).
  Decidido: ligar no Windows (registro+broadcast) E neutralizar a regra no HTML.
- B4 Clique "vai pra verificação": só `openVerifier()` (rodapé `...html:977` colado ao Executar, e menu
  `...html:701`). Reproduzir ao vivo e mitigar.

## Redesenho de gavetas (novo pedido, decidido)
Painel direito vira GAVETA: abas recolhidas empilhadas na borda direita (Editor + Importar), desliza
**sem scrim** (sobrepõe sem bloquear), animação suave/rápida. Gaveta de edição = lista de programas à
esquerda + editor à direita, troca de programa sem fechar. "Adicionar Programa" = importar existentes
(reaproveita `openImporter`, sem backend novo). Padronizar botões Editar/Fechar(→Voltar) ao DS.

## Próximo passo
Executar o plano por etapas (ordem no arquivo do plano), pausando a cada uma. Começar pela etapa 1.

Retomar com: "continuar"
