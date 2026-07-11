# PROTOCOLO GENÉRICO — Experimento de UX: do contexto ditado à decisão documentada
**Versão:** v0 (compilação bruta — REFINAR em sessão dedicada com modelo menor)
**Origem:** sessão FlowNC 10–11/07/2026 (Explorador + Área de Trabalho: mockup + 20 decisões). Genérico: serve a qualquer projeto onde uma ideia de interface/produto precisa virar protótipo validado e decisões documentadas.

> **Instrução ao agente refinador:** não perder NENHUMA regra numerada; pode reorganizar, encurtar frases e padronizar formato. O valor está nas regras e armadilhas, não na prosa.

---

## FASE 0 — Insumos e hierarquia de verdade
1. **O contexto ditado pelo usuário é a fonte primária.** Documento/spec anterior é insumo; em conflito, vale o que o usuário disse por último. Registrar isso por escrito como "ADENDO — fonte primária" no topo da spec.
2. Antes de agir, ler só: contexto do projeto + estado atual (handoff) + o documento alvo. Não varrer o projeto.
3. Descobrir trabalhos anteriores relacionados (experimentos, protótipos) — eles são **pedreira de código/ideias**, nunca base obrigatória.

## FASE 1 — Exploração enxuta (sem subagentes)
4. Exploração inline com busca/leitura direcionada; subagentes só se o usuário pedir.
5. Mapear a superfície que será copiada/estendida: telas, componentes reutilizáveis, mecânicas prontas (gavetas, modais, tabelas), funções JS-âncora. Anotar nomes exatos de classes/ids.
6. Ler o mínimo por arquivo (ranges, greps); arquivos grandes nunca inteiros.

## FASE 2 — Referências de mercado (barato e decisivo)
7. 2–4 buscas web inline: (a) o líder da categoria no domínio (o que ele oferece); (b) padrões de UI equivalentes em produtos maduros; (c) validação da aposta central (alguém já vende isso assim?).
8. Extrair de cada referência UM padrão nomeável (ex.: "NC-Assistant = edição humanizada", "activity bar = trilho de ícones") e usá-lo para ancorar decisões depois.

## FASE 3 — Plano
9. Plano com **índice numerado compacto**: `N. Título — 1 linha — modelo mínimo capaz`. Ordem: dependências → desbloqueadoras → impacto → visual → limpeza.
10. Toda mudança nasce em **cópia isolada** do artefato canônico (nome de arquivo DIFERENTE para não confundir; título interno marcando "experimento — não é o contrato"). O original é intocável e isso é verificável por `git status`.
11. Declarar no plano o que será REUTILIZADO (tabela peça → onde está → uso novo). Proibido inventar componente quando existir equivalente.
12. Decisões técnicas: decidir e apresentar decidido. Decisões de negócio/semântica: listar para o usuário.

## FASE 4 — Execução por etapas com gate
13. Uma etapa por vez; ao fim: reporte curto + lista riscada + esperar aprovação ("pode seguir").
14. Cada etapa termina **testada de verdade** (abrir no navegador/rodar), não só escrita.
15. Validar sintaxe antes do navegador (ex.: extrair blocos `<script>` e compilar com `new Function` via node) — pega erro em segundos.
16. Manter um `NOTAS-DS.md` (ou equivalente): cada componente novo criado, com a base reaproveitada e a etapa. Nada entra no design system antes da aprovação.
17. Preferir **transplantar** (mover nó DOM/bloco existente com ids intactos) a reescrever — handlers e estilos continuam valendo de graça.
18. Prefixar tudo que é novo com um namespace próprio (ex.: `.fx-`, `.cfg-`) para não colidir com o existente.
19. Estados novos derivam dos existentes (seleção, chips, tokens) — não criar estado paralelo para o que já tem dono.

## FASE 5 — Crítica adversarial do próprio trabalho
20. Terminada a construção, trocar de chapéu: criticar o próprio resultado **contra os princípios escritos do projeto** (usá-los como lentes, citando o princípio ferido em cada achado).
21. Classificar: 🔴 conceitual (decidir antes de portar) · 🟡 melhoria forte · 🟢 ideia/futuro. Separar workflow × design.
22. Procurar ativamente estas famílias de defeito (as que mais renderam):
    - **Mesma ação com significados diferentes** conforme o lugar (a "mentira visual": etiqueta ≠ conteúdo);
    - **Estado que não atravessa a fronteira** (seleção/dados perdidos entre telas ou modos);
    - **Dois regimes convivendo sem aviso** (gravação imediata × com confirmação; dois caches do mesmo dado);
    - **Ferramenta longe do momento de uso**;
    - **Ação sem prévia do efeito/alcance** (o que vai gerar; quantos serão atingidos);
    - **Ciclo sem fim declarado** (e daí? do usuário após o clímax);
    - **Feature nova invisível** (icon-only, sem onboarding = não existe);
    - **Clone genérico** (onde está o diferencial do domínio na superfície nova?);
    - **Seleção fantasma** (contador vê o que a tela não mostra);
    - **Inconsistência silenciosa** (larguras/tamanhos variando entre peças equivalentes).
23. Incluir autocrítica honesta de bugs conceituais próprios — a crítica é do resultado, não defesa dele.

## FASE 6 — Decisão item a item com o usuário
24. Uma decisão por vez: problema em linguagem simples (analogia curta) → 2–4 opções com prós/contras → recomendação marcada. Nunca despejar tudo de uma vez.
25. Começar pela **decisão-mãe** (a que resolve outras em cascata); ao fechá-la, marcar as dependentes como "resolvida por X".
26. **Fundamentar decisão de domínio em fonte técnica do próprio projeto** (manual, norma) — no caso: o manual Fanuc mudou a decisão de "troca cega" para "troca com regras + conflito". Se o usuário mandar "procure no manual", isso É a resposta.
27. Reavaliar cada crítica **à luz das decisões já tomadas** antes de perguntar (algumas se resolvem sozinhas — não gastar pergunta).
28. Registrar cada decisão imediatamente numa tabela (item → decisão → porquê resumido), no mesmo documento da crítica.
29. Cuidado com colisão entre proposta nova e princípio do projeto (ex.: placar "minutos poupados" × "nenhum contador estimado") — apontar o conflito e oferecer a versão compatível.

## FASE 7 — Documentação em camadas + encerramento
30. Quatro camadas, cada uma com um papel: **spec de origem** (com adendo da fonte primária) · **crítica** (os porquês dos problemas) · **DECISÕES** (★ fonte de verdade: contexto → decisão → porquê → regra de implementação, por tema) · **notas de DS** (componentes).
31. O documento de DECISÕES fecha com: (a) tabela "registrado para depois / fora do escopo" com o porquê de cada adiamento; (b) roteiro numerado da próxima rodada.
32. Atualizar: contexto canônico (entrada enxuta apontando para os docs — com autorização se for protegido), handoff, memória de longo prazo ("decisões tomadas — não repropor").
33. **Handoff pode ter sido alterado por sessão paralela: LER antes de escrever e MESCLAR as frentes** — nunca sobrescrever o estado alheio.
34. Fim de sessão: commit sem push, porteiro/verificação do projeto, matar processos de fundo (servidores de teste).

## ARMADILHAS OPERACIONAIS (erros vividos — evitar)
35. Automação de navegador: `file://` pode ser bloqueado → servir por HTTP local (`python -m http.server`).
36. Primeiro clique após page-load via CDP é às vezes engolido e screenshots dão timeout transitório → não é bug do código: esperar 2s e repetir; em dúvida, validar a função via `javascript_exec` direto (separa "código quebrado" de "automação flakey").
37. HTML5 drag & drop não dispara por eventos sintéticos de mouse → testar a lógica de drop chamando o handler com um dataTransfer fake.
38. Grep do shell pode falhar silenciosamente onde a ferramenta nativa de busca funciona → preferir a ferramenta.
39. Editar arquivo exige tê-lo lido na MESMA sessão de contexto (inclusive cópias recém-criadas de arquivos já lidos).
40. Verificar convenções antes de usar (ex.: classe de estado era `.dirty`, não `.lit`) — 30s de grep evita estado morto.
41. Loop de render agrupado: manter o corpo original intacto e envolver com o loop externo (grupos) — cirurgia mínima, zero regressão nas features das linhas.
42. Persistência local (localStorage) tem cota: try/catch com aviso amigável, nunca falha silenciosa.
43. Avaliação de expressão do usuário (calculadora): sanitizar por whitelist de caracteres antes de qualquer eval/Function.

---

## Proposta de uso (além do refino)
- Refinar este v0 em sessão dedicada (modelo menor serve): padronizar formato, transformar em checklist executável por fase, talvez dividir em "protocolo" + "biblioteca de famílias de defeito" (item 22, que é reutilizável até para revisar features prontas).
- Depois do refino: registrar gatilho no CLAUDE.md global ("experimento de UX / prototipar ideia" → abrir este protocolo), e copiar para a central pessoal (`Desktop/central_rafael/`) para uso em outros projetos.
