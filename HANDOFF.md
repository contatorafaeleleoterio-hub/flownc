# Handoff — FlowNC — 29/06/2026

Status: **Contrato atualizado validado no app real + EXE portátil gerado e testado.** Pronto para uso em pendrive.

Feito (esta sessão):
- **Validação ponta-a-ponta do contrato atualizado:** `qa_agent_test.py` dirigiu a UI real (HTML no QWebEngine, via ponte) — **17/17 fluxos PASS, 0 falha, zero erro de console** (abrir, navegar Painel/Verificador/Lote/Editor 2D + 4 abas, importar pasta→área, substituir M08→M09, conferir, **publicar gravando no disco**, inputs inválidos, conflito de código ausente, remover programa). Mais **225 testes pytest verdes**. Nenhuma divergência → nenhum código alterado.
- **Marca/versão/direitos (commit `d125068`):** cabeçalho ganhou ® discreto na marca + selo "v4.0 · Trial" (azul da marca); rodapé do menu com linha discreta "© 2026 Rafael Eleotério · Todos os direitos reservados"; modal "Sobre" (clique no selo) com versão+Trial+copyright. Tokens 100% do DS. **Mestre escolheu ® e v4.0** (alertado: ® só é correto se a marca estiver registrada no INPI — providenciar registro). QA 17/17 reverde.
- **EXE portátil gerado, RECRIADO com as marcas e validado:** `flownc/build_exe.ps1` (PyInstaller via `FlowNC.spec`) exit 0; contrato empacotado contém o selo v4.0/Trial; recursos conferidos (HTML, fontes IBM Plex, logo, `data`/`data_default`); smoke estável. Pasta ≈559 MB.
- O "Logging error" que aparece no meio do log do PyInstaller é **benigno** (aviso cosmético de plugin QML opcional ausente) — não afeta o build.

Onde parou: tudo validado e empacotado; entregue o caminho da pasta para o Mestre testar no pendrive.

Próximo passo: Mestre testa o EXE no pendrive e dá retorno. Se ok, retomar features do PRD (ex.: restaurar biblioteca editável — regressão do port; tela Painel/dashboard ainda placeholder). A mudança OpenSpec `seletor-maquina-backend` pode ser arquivada com `opsx:archive`.

Blockers: nenhum. Rodar python/git/build pela ferramenta **Bash** (e o build longo via PowerShell em background). As 7 PNGs em `_descarte/.../baseline/` no working tree são área obsoleta — **não commitar**.

Entrega (pendrive): `C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\flownc\dist\FlowNC` (copiar a pasta inteira, rodar `FlowNC.exe`).

Arquivos-chave: `flownc/FlowNC.spec`, `flownc/build_exe.ps1`, `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, `flownc/ui/web_bridge.py`, `flownc/tests/qa_agent_test.py`.

Retomar com: "continuar".
