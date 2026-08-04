# tela-verificacao Specification

## Purpose

Atender o **Caminho C — conferência dirigida** (`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md` §2.2 e §3.7).

O operador precisa rodar uma operação específica na qual um determinado código **não pode existir em hipótese alguma** — ou, ao contrário, **precisa obrigatoriamente existir**. Ele **já sabe qual código está procurando**; não está explorando o conteúdo dos arquivos para descobrir do que se tratam.

Isso não é auditoria genérica. É **responder com certeza uma pergunta fechada** sobre o lote inteiro, sem que o operador tenha que abrir programa por programa e caçar a ocorrência dentro de arquivos longos — trabalho que hoje se repete em 2, 4, 6 ou mais programas por vez.

> **Lacuna conhecida (registrada em 04/08/2026):** presença/ausência **sem posição** resolve metade do problema — o operador confirma que o código está lá e ainda precisa ir até ele. O custo real dele é **localizar**. Fechar essa lacuna exige linha/ocorrência e navegação direta ao ponto. Não implementar sem aprovação do Mestre (`docs/_canonico/09-GUIA-INTERACOES.md` §Verificador).

## Requirements
### Requirement: Exibição do relatório de presença de códigos por programa

A tela de Verificação SHALL exibir uma tabela com o relatório do cruzamento de códigos configurados versus programas marcados.

#### Scenario: Roda a verificação com sucesso
- **WHEN** o operador clica no botão "Verificar Lote" tendo programas marcados
- **THEN** o relatório exibe a tabela com o nome do arquivo na primeira coluna e a contagem/presença de cada código (✓ com quantidade) ou ausência (— ou ✗ para códigos mandatórios) nas demais colunas.

#### Scenario: Termina sem publicar nada
- **WHEN** o operador roda a verificação, lê o relatório e sai da tela sem montar nenhuma edição
- **THEN** o sistema trata isso como **conclusão legítima** do trabalho — não como trabalho abandonado, rascunho pendente ou fluxo interrompido.
- **Motivo:** o Caminho C termina aqui na maioria das vezes; confirmar que está tudo certo **é** o resultado esperado (`docs/_canonico/08-DECISOES.md` `#18`).

