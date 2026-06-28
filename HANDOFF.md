# Handoff — FlowNC — 2026-06-28 (Padronização de botões contra o DS)
Status: Concluída a padronização de botões do painel (DS primeiro). Commitado (sem push). Aguardando revisão visual do Mestre.

Feito nesta sessão:
- **DS (`03` HTML + `04` md v2.3.0):** 2 variantes aditivas para fechar lacunas — `.cta.md` (laranja 44px, sem contorno interno; ação principal de cartão/modal) e `.ghost.xs` (28px, fechar inline). Showcase + tabela de mapeamento contrato→DS. Resto já existia no DS (`.cta`, `.ghost`, `.iconly/.sm`, `.seg/.segb`, `.btn-rowedit/.btn-rowdel`, `.btn-act`, `.ed-save`, `.toolrail`).
- **Painel `01`:** inserido o catálogo oficial de botões do DS e migrados TODOS os botões; removidas ~14 classes próprias (`.btn-add`, `.btn-cta`, `.btn-exec`, `.btn-confirm`, `.btn-sm`, `.btn-ghost-sm`, `.btn-addprog`, `.btn-verif`, `.btn-close`, `.btn-cancel`, `.btn-edit/.btn-del`, `.fbtn`, `.close-detail`, `.btn-save`). Mapeamento: laranja principal→`.cta.md`, Executar→`.cta` (56px), contornos→`.ghost`, editar/excluir→`.btn-rowedit/.btn-rowdel`, lupa→`.iconly.sm`, fechar-detalhe→`.ghost.xs`. `.segb`/`.btn-act`/`.ed-save`/`.tb-ic` intactos.
- **`02-CONTEXTO` §12:** regra permanente "botões = catálogo do DS".
- Verificação: 0 usos de classe antiga (só restam `id="btn-add"`/`id="btn-exec"`); ponte usa id, não classe; **215 testes verdes**. Commit `68183d1`.

Onde parou: commit feito; mudanças visuais pequenas a conferir (contornos a 34px; ícone/sombra do Executar no padrão DS).
Próximo passo: revisão visual do Mestre no `01` (navegador); depois validar a UI real no app (QWebEngine carrega o `01`).
Blockers: nenhum.
Arquivos tocados: `docs/_canonico/{01-PAINEL-CONTRATO-VISUAL.html, 02-CONTEXTO-FLOWNC.md, 03-DESIGN-SYSTEM.html, 04-DESIGN-SYSTEM.md}`.
Retomar com: "continuar"
