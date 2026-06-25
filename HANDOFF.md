# Handoff — FlowNC — 2026-06-25

Status: **Fase 2 de Padronização de Cartões e Ações em andamento**. Changes C1, C2 e C3 estão 100% concluídas.

Feito nesta sessão:
- **Change C2 (`biblioteca-codigos-e-blocos`)**: Separada listagem em Códigos Simples e Blocos na biblioteca; adicionada edição de registros; implementado autocomplete com `QCompleter` nos combos editáveis e adição de botão inline para salvar novos códigos válidos diretamente na biblioteca.
- **Change C3 (`config-edicao-multitipo`)**: Estendido `config_store.save_config` e o compositor para serializar os 3 tipos de edições (`swap`, `ins` e `rename`). Implementada migração leve em `load_config` para aceitar formatos legados (listas ou objetos antigos).
- **Testes & Qualidade**: Adicionados novos testes unitários. Suíte de 200 testes passando (100% verde). Ruff e Mypy limpos.
- Ambas as propostas foram arquivadas no OpenSpec e integradas às especificações principais.

Onde parou: C2 e C3 integradas e commitadas.
Próximo passo: Iniciar a Change C4 (`linha-de-programa-unica`).
Blockers: Nenhum.
Retomar com: "continuar".
