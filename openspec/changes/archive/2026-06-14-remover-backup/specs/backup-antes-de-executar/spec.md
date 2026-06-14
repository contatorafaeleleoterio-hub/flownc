## REMOVED Requirements

### Requirement: Controle de backup na tela Lote, antes do CTA

**Reason**: O backup dentro do app é redundante na oficina — os programas já têm cópia-mestre no PC
dos programadores. O controle de pasta de backup na tela Lote é removido por completo.
**Migration**: Não há substituto no app. A escrita segue atômica + SHA-256 (sem corrupção); a
recuperação de originais fica a cargo do backup mantido fora do app.

### Requirement: Estado "não configurado" sem caminho fake

**Reason**: Sem controle de backup, não há estado "não configurado" a exibir.
**Migration**: Nenhuma — o conceito de pasta de backup deixa de existir na UI.

### Requirement: Guarda de backup ao executar

**Reason**: Sem pasta de backup, não há o que validar antes de "Conferir lote →"; o CTA volta a
depender apenas de edições e programas.
**Migration**: O clique em "Conferir lote →" abre a conferência direto quando há ao menos 1 edição e
todas as edições têm programas.
