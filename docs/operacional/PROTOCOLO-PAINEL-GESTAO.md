# Protocolo de Integração — Painel de Gestão FlowNC (Claude Code)

Este documento especifica o protocolo técnico de comunicação que os agentes automáticos de IA (Claude Code, Gemini, etc.) devem seguir ao interagir com a API do Painel de Gestão FlowNC V4.

---

## 1. Regras de Acesso e Credenciais

*   **Identificação**: O agente deve enviar o header `Authorization: Bearer <token>` em todas as chamadas de API.
*   **Token**: O valor do token é configurado no Cloudflare Worker sob o secret `PAINEL_TOKEN_AGENTE`.
*   **Isolamento**: O agente **nunca** deve utilizar a senha do Mestre ou tentar logar simulando a interface humana para evitar invalidar cookies do Mestre.

---

## 2. Operações Suportadas

### A. Leitura de Estado (Início de Turno)
Ao iniciar uma sessão, o agente deve carregar os dados brutos e analíticos do projeto.

*   **Endpoint**: `GET /api/estado`
*   **Headers**:
    ```http
    Authorization: Bearer <PAINEL_TOKEN_AGENTE>
    Accept: application/json
    ```
*   **Resposta**: Retorna o JSON contendo os dados do banco KV + bloco `analytics` calculado.

Exemplo de chamada com curl:
```bash
curl -H "Authorization: Bearer $PAINEL_TOKEN_AGENTE" https://<url-do-worker>/api/estado
```

### B. Escrita de Estado (Fim de Turno)
Ao finalizar as tarefas e antes de encerrar o handoff, o agente deve sincronizar os avanços.

*   **Endpoint**: `POST /api/estado`
*   **Headers**:
    ```http
    Authorization: Bearer <PAINEL_TOKEN_AGENTE>
    Content-Type: application/json
    ```
*   **Restrição de Escrita**: O agente é autorizado a enviar atualizações **apenas** nos seguintes campos do JSON:
    *   `gates`: Para marcar status de gates do progresso.
    *   `itens`: Para alterar status de refatorações (`ITEM-01` a `ITEM-09`).
    *   `dividas_sincronia`: Para catalogar novas divergências detectadas ou remover as resolvidas.
    *   `historico_sessoes`: Para fazer um *append* (inserir no fim) do histórico da sessão recém-concluída.
*   **Campos Protegidos**: O agente **não deve** sobrescrever os campos `roadmap` ou `pendencias` sem instrução direta e explícita do Mestre no chat.
*   **Propriedades Automáticas**: O Worker salvará a data/hora atual em `atualizado_em` e marcará `atualizado_por = "agente"` de forma automática.

Exemplo de payload do POST (patch parcial/completo das áreas permitidas):
```json
{
  "gates": [ ... ],
  "itens": [ ... ],
  "dividas_sincronia": [ ... ],
  "historico_sessoes": [
    ...
    {
      "sessao": 19,
      "data": "2026-07-22",
      "resumo": "Painel V4 completo implementado, arquivos criados e validados.",
      "origem": "claude_code"
    }
  ]
}
```

---

## 3. Rotina de Sincronização nos Agentes

Ao final de cada sessão, o agente executará os seguintes passos de higiene:
1. Validar as modificações contra o checklist local de testes.
2. Preparar o JSON com as alterações permitidas.
3. Fazer o `POST /api/estado` para registrar a sessão.
4. Gerar o `HANDOFF.md` e a página interativa de entrega local.
