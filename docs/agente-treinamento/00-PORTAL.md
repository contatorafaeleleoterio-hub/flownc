# FlowNC — Portal de Treinamento de Agentes

> Este diretório contém os documentos essenciais para treinar um novo agente sobre o FlowNC.

## Ordem de leitura

| Documento | Conteúdo | Quando ler |
|-----------|----------|------------|
| [`01-FLOWNC-ESSENCIAL.md`](./01-FLOWNC-ESSENCIAL.md) | Produto, propósito, regras, DS, proibições, estado atual | **Sempre (primeiro)** |
| [`02-FLOWNC-TECNICO.md`](./02-FLOWNC-TECNICO.md) | Stack, ponte UI↔Python, domínio CNC, módulos, comandos | Quando a tarefa envolver código |

## O que estes documentos NÃO contêm

- Histórico completo de decisões → `docs/_canonico/08-DECISOES.md`
- Comportamentos detalhados de UI → `docs/_canonico/09-GUIA-INTERACOES.md`
- Tokens e componentes visuais completos → `docs/_canonico/03-DESIGN-SYSTEM.html`
- Estado atual da sessão → `HANDOFF.md`
- Plano ativo detalhado → `PLAN.md`

## Resumo do produto em 3 linhas

O **FlowNC** é um **Editor CNC** desktop Windows que aplica edições em lote em múltiplos programas G-code ao mesmo tempo (substituir, inserir, renomear, remover). A UI é um HTML (`docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`) carregado no Qt via QWebEngine e conectado ao Python por uma ponte (`web_bridge.py`). O slogan é *"Edição de múltiplos programas, sem medo de errar."*
