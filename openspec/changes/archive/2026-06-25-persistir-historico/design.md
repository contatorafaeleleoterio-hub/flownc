## Context

O histórico de publicações do FlowNC é mantido em memória no maestro da interface (`MainWindow`) sob `self._historico_entries`. Ao reiniciar o aplicativo, o histórico é perdido. O objetivo deste design é persistir o histórico em disco no arquivo `history.json` e carregá-lo na inicialização de forma segura.

## Goals / Non-Goals

**Goals:**
- Criar a resolução do caminho de persistência `history.json` através do módulo `app_paths`.
- Criar um módulo `core/history_store.py` encapsulando a modelagem da entidade do histórico e as funções de carregamento/salvamento usando `core.json_store`.
- Integrar a leitura e a escrita do histórico no ciclo de vida de `MainWindow`.
- Garantir comportamento resiliente de leitura (fallback para lista vazia) caso ocorram erros de E/S ou formato inválido do JSON.

**Non-Goals:**
- Implementar a funcionalidade de restauração de originais (que faz parte da Change C7/C8 ou de escopos futuros).
- Criar mecanismos de backup de histórico no app.

## Decisions

- **Decisão 1: Criação do arquivo `core/history_store.py`**
  - *Contexto:* `PublicacaoEntrada` estava definida em `ui/modals/publicacao_modal.py`, o que impediria o seu uso limpo em `core/` sem violar a regra de dependência de camadas (core não importa ui).
  - *Ação:* Mover a definição de `PublicacaoEntrada` para `core/history_store.py` (ou `core/history.py`) e fazer a UI importá-la de lá.
  - *Alternativas:* Manter em `ui` e serializar como dicionários puros em `core`. Rejeitado para preservar a tipagem forte do `PublicacaoEntrada` em todo o código.

- **Decisão 2: Uso do `write_json_atomic` para salvar o histórico**
  - *Contexto:* Toda nova publicação deve gravar o histórico atualizado em disco com segurança contra interrupções.
  - *Ação:* Usar `write_json_atomic` do `core.json_store` que faz escrita atômica com troca segura no Windows.
  - *Alternativas:* Usar `json.dump` direto. Rejeitado pois erros de energia ou crash no meio do dump corromperiam o arquivo permanentemente.

- **Decisão 3: Tratamento de exceção de leitura permissivo (degradação suave)**
  - *Contexto:* Um arquivo de histórico malformado ou corrompido não deve travar a abertura do aplicativo.
  - *Ação:* Envolver toda a decodificação do histórico com `try ... except Exception:` retornando uma lista vazia `[]` em caso de erro, e logando de forma silenciosa ou ignorando.

## Risks / Trade-offs

- **[Risco]** Mudança na dataclass `PublicacaoEntrada` futuramente pode invalidar arquivos `history.json` antigos salvos em disco.
  - *Mitigação:* Usar chaves dinâmicas com fallbacks (ex: `data.get("renomeados", 0)`) na reconstrução do objeto no carregamento.
