# Handoff — FlowNC — 2026-06-14

Status: Nova feature "Renomear programa" prototipada no mockup v4 (aguardando validação visual do Mestre).

Feito nesta sessão:
- **Nova função "✎ Renomear programa"** no mockup `mockups/painel-final.v4.html` (MOCKUP PRIMEIRO), como 3º tipo de edição ao lado de "Inserir bloco".
- **Decisões do Mestre:** muda o NOME DO ARQUIVO no disco (extensão mantida); formato personalizado (prefixo + nº inicial); dinâmica "1 por vez": escolhe 1 programa → confirma nome → "+ Adicionar ao lote" → número incrementa sozinho + programa sai da seleção → repete; pode digitar qualquer nome.
- **Implementado no mockup:** aba + compositor (prefixo/início/programa/novo nome), auto-incremento, auto-desmarcar, cartão `de → para`, detecção de nome repetido (âmbar + chip + Publicar bloqueado), resumo na Conferência, renomeação real em 2 fases no Publicar, CSS.
- **Plano completo** salvo em `C:\Users\USUARIO\.claude\plans\quero-adicionar-uma-nova-jolly-toast.md` (mockup→core→app→testes) — NÃO aprovado ainda (ExitPlanMode rejeitado: Mestre pediu mockup primeiro).

Onde parou: mockup pronto e aberto no navegador para validação visual.

Próximo passo: Mestre valida o mockup; depois criar a mudança OpenSpec `renomear-programa-lote` e PORTAR para o app (`flownc/`) — destaque: nova função de core p/ renomear arquivo no disco com segurança (hoje só reescreve conteúdo, nunca renomeou), com testes próprios.

Blockers: Aguardando validação visual do Mestre.

Arquivos tocados: mockups/painel-final.v4.html, HANDOFF.md.

Retomar com: "continuar"
