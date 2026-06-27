# Protocolos de Desenvolvimento e Sessão — FlowNC

Este diretório centraliza as orientações e diretrizes de trabalho para agentes e desenvolvedores do FlowNC. O cumprimento estrito destes protocolos garante a integridade da arquitetura, a fidelidade visual e a governança de código e versão.

---

## 1. Índice de Documentos e Direções

* **Protocolo de Revisão Visual:**
  Rotina de verificação lado a lado para garantir que o aplicativo atinja 100% de conformidade visual com o mockup canônico.
  [PROTOCOLO-REVISAO-VISUAL.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/Protocolos/PROTOCOLO-REVISAO-VISUAL.md)

* **Protocolo de Execução da Missão (Lote Fiel ao Contrato):**
  Roteiro de execução cíclico e interativo para auditoria, correção, validação e handoff no alinhamento da tela Lote com o mockup.
  [PROTOCOLO-EXECUCAO-MISSAO-LOTE.md](file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/Protocolos/PROTOCOLO-EXECUCAO-MISSAO-LOTE.md)

* **Regra de Ouro do Design (Mockup-Primeiro):**
  Toda e qualquer alteração de interface e comportamento visual nasce obrigatoriamente primeiro no mockup canônico:
  ```
  C:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\_canonico\01-PAINEL-CONTRATO-VISUAL.html
  ```
  Apenas após homologação e ajuste dos tokens no design system, a mudança é portada para o código de produção em `flownc/`.

* **Regra de Fidelidade Visual (Inegociável):**
  Qualquer variação de layout, espaçamento, cor, tipografia ou comportamento contra o mockup/design system é classificada como **defeito (bug) a corrigir**, não variação aceitável. Portes "aproximados" são estritamente proibidos.

* **Regras de Entrega de Arquivos (IA para Usuário):**
  Sempre que um documento, código ou executável for solicitado ou entregue ao usuário, forneça o **caminho absoluto e local exato** dentro de um bloco de código (` ``` `) para permitir cópia automática de um clique. Explique que links `file://` abrem apenas abas internas no chat e não o Explorer do Windows diretamente.

---

## 2. Protocolos de Ciclo de Vida da Sessão

### A. Início de Sessão (Gatilho: "continuar")
1. Ler **apenas** `AGENTS.md` + `docs/_canonico/02-CONTEXTO-FLOWNC.md` + `HANDOFF.md`.
2. Resumir em até **3 linhas** (onde parou + próximo passo) e aguardar confirmação ou executar.
3. **Não varrer o projeto** sem necessidade (poupa tokens e evita poluição de contexto).

### B. Fim de Sessão (Gatilho: "fim de sessão" ou "encerrar sessão")
1. Atualizar o arquivo `HANDOFF.md` (máximo de 20 linhas contendo: o que foi feito, onde parou e próximo passo).
2. Consolidar no arquivo `docs/_canonico/02-CONTEXTO-FLOWNC.md` o que mudou de duradouro (decisões, padrões, aprendizados, o-que-não-fazer).
3. Registrar novas lições aprendidas no arquivo `LESSONS.md` se houver erro/correção relevante na sessão.
4. Atualizar o arquivo `MEMORY.md` caso tenha ocorrido alteração no estado macro do projeto.
5. Executar `git add` + `git commit` das alterações locais da sessão (não fazer push).
6. Confirmar em **2 ou 3 linhas** o que foi salvo e encerrar a resposta.

---

## 3. Protocolos de Ciclo de Vida de Mudanças (OpenSpec)

Qualquer nova funcionalidade ou correção de bug de médio/grande porte deve passar pelo fluxo experimental do OpenSpec:
1. **`propose`**: Propor a change descrevendo o escopo técnico. Gera uma proposta de tarefas em `openspec/changes/`.
2. **`apply`**: Implementar as tarefas propostas uma a uma de forma atômica.
3. **`verify`**: Rodar a validação de qualidade (pytest, ruff e mypy no ambiente virtual `flownc/.venv`).
4. **`archive`**: Arquivar a change concluída, movendo a pasta para o arquivo histórico.
