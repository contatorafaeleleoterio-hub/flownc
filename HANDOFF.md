# Handoff — FlowNC — 2026-06-25

Status: **Fase 2 de Padronização de Cartões e Ações em andamento**. Changes C1, C2, C3, C4, C5, C6 e C7 estão 100% concluídas e arquivadas.

Feito nesta sessão:
- **Change C4 (`linha-de-programa-unica`)**: Componente `FileRow` unificado e extraído para `flownc/ui/components/file_row.py`, utilizado nos três consumidores.
- **Change C5 (`tela-verificacao`)**: Nova tela de Verificação implementada (`flownc/ui/screens/verificacao_screen.py`) com relatório código × programa e chips de códigos a checar, registrada no rail e integrada ao fluxo de lote.
- **Change C6 (`persistir-historico`)**: Persistência do histórico de publicações em disco (`history.json`) via gravação atômica, integrada no maestro de interface (`MainWindow`) com carregamento automático e tratamento silencioso contra falhas de E/S ou formato inválido.
- **Change C7 (`editor-busca-substituir`)**: Redesenho completo da barra de busca e substituição do editor unificada em linha única compacta, remoção do "Um a um" antigo, reposicionamento do botão Salvar e do botão Inserir Bloco para uma barra superior dedicada e correção da box de aviso contra transbordamento.
- **Testes & Qualidade**: Suíte de 204 testes passando (100% verde). Ruff e Mypy limpos.

Onde parou: C7 arquivada no OpenSpec e integrada no repositório.
Próximo passo: Propor e iniciar a Change C8 (`conformidade-visual`).
Retomar com: "continuar".
