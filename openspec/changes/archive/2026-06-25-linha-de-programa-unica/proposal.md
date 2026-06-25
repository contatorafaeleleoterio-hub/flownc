## Why

O FlowNC possui múltiplos locais onde exibe detalhes sobre arquivos de programas CNC (nome, data de modificação, tamanho e ações), levando a código duplicado e inconsistências visuais/comportamentais. Unificar esses componentes garante consistência de layout (estilo Windows Explorer densa) e facilita a manutenção do código.

## What Changes

- Extração do componente de linha de programa (`_FileRow` ou equivalente) de `program_list_v4.py` para um componente reutilizável.
- Substituição da renderização de linhas de arquivo no Accordion (em `compositor_v4.py`) para utilizar este novo componente de linha unificado.
- Preparação do componente unificado de linha para ser utilizado futuramente na tela de Verificação (`verificacao_screen.py` na change C5).
- Uso consistente do `stat()` do arquivo para obter a data de modificação real e o tamanho do arquivo em disco.

## Capabilities

### New Capabilities
- Nenhuma.

### Modified Capabilities
- `tela-lote-layout`: Unificação e padronização da exibição de linhas de programa de forma consistente em todas as telas do app.

## Impact

- `flownc/ui/components/program_list_v4.py` (origem e refatoração do componente)
- `flownc/ui/components/compositor_v4.py` (uso do componente no acordeão de programas)
- `flownc/ui/screens/verificacao_screen.py` (futuro consumidor na C5)
