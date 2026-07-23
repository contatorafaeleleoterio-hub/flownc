# Guia de Operação e Páginas — FlowNC Painel de Gestão V4

Este guia detalha o funcionamento, arquitetura e manual de cada tela do **Painel de Gestão FlowNC V4** (ferramenta administrativa pessoal do Mestre).

---

## 1. Visão Geral e Arquitetura

O Painel de Gestão V4 foi construído para funcionar de forma online e desacoplada, utilizando a infraestrutura serveless da **Cloudflare**:

*   **Hospedagem & URL de Produção**: Projeto Cloudflare Pages dedicado **`flownc-painel`** rodando em **`https://flownc-painel.pages.dev`**.
*   **Front-end (Cloudflare Pages)**: Servido de forma estática via `index.html` (portado do `FlowNC-Painel-v4.html`, utiliza o Design System próprio do FlowNC).
*   **Back-end (Pages Functions)**: Gerencia as rotas de API em `deploy/functions/api/` (`_auth.js`, `login.js`, `logout.js`, `estado.js`).
*   **Banco de Dados (Cloudflare KV)**:
    *   `flownc:painel`: Armazena o JSON de estado do projeto (Gates, Itens, Roadmap, Pendências, Dívidas e Histórico).
    *   `session:<token>`: Mantém os tokens de sessão ativos de humanos para autenticação via cookies `HttpOnly`.

---

## 2. Fluxo de Autenticação

Ao acessar o painel:
1. O navegador tenta ler a rota `GET /api/estado`.
2. Se a API retornar `401 Unauthorized` (indica falta de cookie de sessão válido), o painel oculta a interface principal e ativa uma **Tela de Login** integrada.
3. Ao digitar a senha de acesso, a aplicação realiza um `POST /api/login`. Caso seja válida (conforme o secret `PAINEL_SENHA` do Cloudflare Worker), o back-end devolve um token de sessão salvo no KV e injetado via cookie `session_token` com propriedades `HttpOnly; Secure; SameSite=Strict`.
4. Uma vez logado, a interface principal é liberada e as chamadas subsequentes fluem normalmente.

*Nota para o Agente (Claude Code/Gemini):* Os agentes acessam a API utilizando um token Bearer direto via cabeçalho `Authorization: Bearer <PAINEL_TOKEN_AGENTE>` dispensando cookies, o que evita colidir com a sessão do Mestre.

---

## 3. Guia das Telas

### A. Visão Geral (Dashboard)
A tela inicial fornece uma visão macro da saúde do projeto de forma consolidada:
*   **Cartões de Métricas (Analytics)**: Exibem dados calculados on-the-fly pelo Worker:
    *   **Gate atual**: Número do gate ativo da implantação.
    *   **Itens concluídos**: Fração de itens da refatoração já concluídos (X de 9).
    *   **Dívidas de sincronia**: Total de inconsistências visual/layout mapeadas e pendentes de resolução.
    *   **Pendências**: Quantidade de pendências operacionais ativas.
*   **Controle de Gates**: Linha de tempo visual que representa as etapas da esteira de implantação. O Mestre pode clicar em qualquer Gate para marcá-lo como o "Gate atual" ativo (atualizando o estado do projeto).
*   **Itens em Andamento**: Lista dinâmica que exibe apenas as refatorações que estão com status "Em Andamento", provendo foco imediato.
*   **Banner de Alerta**: Se houver pendências marcadas como "Urgente", um banner laranja destacado aparecerá no topo do dashboard listando as descrições.

### B. Itens da Refatoração
Aba dedicada ao progresso das metas físicas (ITEM-01 a ITEM-09):
*   Exibe a lista dos 9 itens principais descritos nas regras.
*   **Edição Inline**: Clicar no botão de lápis (editar) abre inputs rápidos para modificar o título do item e adicionar notas/observações de dependência diretamente sobre a linha.
*   **Pílulas de Status**: Clicar na pílula de status (`Concluído`, `Em andamento`, `Pendente` ou `Bloqueado`) abre um popover flutuante para alterar rapidamente o status do item sem precisar entrar no modo de edição textual.

### C. Roadmap
Painel no formato bento de 3 colunas temporais:
*   **Colunas**: `Now` (o que está sendo feito), `Next` (próxima leva) e `Later` (ideias/melhorias de longo prazo).
*   **Adicionar Item**: Clicar no botão "+ Adicionar" abre um modal integrado para definir o título, descrição curta e categoria (Técnico, Produto ou Negócio). A categoria muda a cor do badge no cartão do roadmap.
*   **Remover Item**: Cartões possuem botão de lixeira para remoção instantânea.

### D. Dívidas de Sincronia
Tabela de monitoramento de fidelidade entre Mockups/Design System e o aplicativo Qt real:
*   Exibe colunas para: ID da dívida, descrição da inconsistência física, gravidade (`Leve`, `Moderada`, `Crítica`) e arquivos envolvidos.
*   **Adicionar Dívida**: Abre um modal integrado que autossugere o próximo identificador incremental (Ex: `DIV-04`) e solicita os detalhes.
*   **Ação de Resolver**: Clicar no check verde em uma linha remove a dívida de sincronia do banco de dados (arquivando-a como resolvida).

### E. Pendências
Espaço para anotações soltas e rápidas de chão de fábrica e marketing:
*   **Adicionar Pendência**: Modal contendo a descrição da pendência e um toggle (checkbox) para definir se ela é **Urgente**. Pendências urgentes geram o alerta no topo do Dashboard.
*   **Remover**: Botão rápido de exclusão/conclusão ao lado de cada cartão de pendência.

### F. Histórico de Sessões
Histórico retrospectivo de commits e sessões do projeto:
*   Registrado automaticamente pelo Agente de IA ao final do turno (`GET/POST /api/estado`).
*   **Inserção Manual**: O Mestre pode clicar em "+ Registrar sessão manual" para abrir um modal e cadastrar uma sessão própria (informando o número e resumo do que foi trabalhado). O painel marcará a origem como "Manual" e salvará a data atual automaticamente.

---

## 4. Guia Técnico e Configuração de Deploy

Para rodar e implantar a infraestrutura completa do painel:

### 1. Criar o Namespace KV no Cloudflare
Execute o comando wrangler na pasta do seu projeto Cloudflare:
```bash
wrangler kv:namespace create FLOWNC_PAINEL
```
Guarde o ID gerado e configure o bind no arquivo `wrangler.toml` do Worker:
```toml
kv_namespaces = [
  { binding = "FLOWNC_PAINEL", id = "ID_GERADO_AQUI" }
]
```

### 2. Configurar os Secrets
Adicione as credenciais de segurança (Mestre e Agente):
```bash
wrangler secret put PAINEL_SENHA
wrangler secret put PAINEL_TOKEN_AGENTE
```

### 3. Deploy do Worker
Com o arquivo `worker.js` posicionado no diretório de deploy:
```bash
wrangler deploy
```

### 4. Deploy da UI Estática (Cloudflare Pages)
Alponte o `fetch()` no arquivo `FlowNC-Painel-v4.html` para a URL do seu Worker publicado (se estiver rodando no mesmo domínio Pages via rotas, pode manter o caminho relativo `/api/...` atual). Publique o diretório do HTML estático no Pages.
