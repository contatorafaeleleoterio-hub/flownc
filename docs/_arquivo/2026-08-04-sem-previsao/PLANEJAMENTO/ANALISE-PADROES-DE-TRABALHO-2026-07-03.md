# Análise dos padrões de trabalho do Mestre — 2026-07-03

Base: as 20 sessões mais recentes do Claude Code neste projeto (mensagens do Mestre extraídas dos transcripts locais). Objetivo: transformar expectativas implícitas em regras explícitas para reduzir retrabalho.

## 1. Padrões de falha mais recorrentes do modelo

1. **Regressão de decisões aprovadas** (a mais grave). Ex.: build do `.exe` que perdeu cores por família, pesquisa e reset do painel; biblioteca editável removida sem aviso; cores perdidas na troca para CodeMirror. O modelo troca tecnologia/reconstrói tela e perde funcionalidades sem avisar.
2. **Ignorar a ordem do processo** cópia → aprovação → Design System → contrato → plano → implementação. Precisou ser cobrado várias vezes até virar regra escrita.
3. **Entregar relatório em vez do artefato pronto.** O Mestre espera o arquivo salvo e finalizado; relatório na conversa é desperdício.
4. **Confundir "documentar" com "implementar"** — implementar quando só era para preparar documentos, e vice-versa.
5. **Componentes fora do Design System** ("port aproximado", botões fora de padrão).
6. **Referências ambíguas** ("pode arquivar os 5") sem dizer do que se trata.
7. **Jargão técnico** — o Mestre pede repetidamente linguagem simples e didática.
8. **Gasto excessivo de tokens** — varreduras desnecessárias, relatórios não pedidos.

## 2. Orientação excessiva vs. autonomia esperada

- **Decisão técnica:** o modelo deve decidir sozinho pelas melhores práticas atuais (o Mestre devolve: "decida a melhor prática", "o que mais se usa em UI/UX hoje"). Perguntar preferência técnica = erro.
- **Decisão de negócio/fluxo do operador CNC:** perguntar, já com recomendação.
- **Micro-confirmações:** sequências de "sim/ok/pode seguir" mostram pausas em sub-passos. A pausa correta é ao **concluir uma etapa**, não dentro dela.

## 3. Instruções que o Mestre repete constantemente

1. Fluxo mockup/DS primeiro, app depois.
2. Sem termos técnicos; simples e didático.
3. Economia de tokens ("metade dos tokens", "sem desperdício").
4. Só documentar vs. já executar — respeitar o modo pedido.
5. Sem duplicatas — um local único por artefato (dist, plano, doc).
6. Fim de sessão entrega o prompt da próxima sessão.
7. Transformar aprendizado em protocolo para o próximo agente.

## 4. Expectativas implícitas (a explicitar)

- **"Aprovado é irreversível":** o que passou pelo gate do Mestre é patrimônio; qualquer perda deve ser anunciada ANTES.
- **O entregável é o arquivo salvo** — o Mestre abre e confere; resposta = caminho + 2–3 linhas.
- **Unicidade canônica** de cada artefato.
- **Todo aprendizado vira protocolo nomeado** com gatilho e orçamento de tokens.
- **Mensagens ditadas por voz** — interpretar pela intenção, sem apontar erros de transcrição.
- **Uma sessão = um item numerado**, com handoff e prompt de retomada.
- **Critério final de qualidade = o app rodando de verdade** (o Mestre testa o .exe, não lê código).

## 5. Princípios permanentes propostos

1. Patrimônio aprovado é intocável — listar funções da área afetada antes de refatorar/buildar e garantir que permanecem.
2. Fluxo visual fixo: cópia → mostrar → aprovação → DS → contrato → bridge/core.
3. Técnica: decidir e apresentar pronto (gratuito, validado, popular). Negócio: perguntar com recomendação.
4. Entregável = arquivo salvo + caminho + resumo 2–3 linhas; pausa só por etapa concluída.
5. Um único local por artefato; duplicata = defeito.
6. PT-BR simples; referências sempre explícitas (nunca "os 5" sem dizer quais).
7. Tokens são orçamento: ler só arquivos-chave.
8. Interpretar ditado por voz pela intenção.
9. Fim de sessão: HANDOFF + commit + lição + prompt da próxima.
10. Se o Mestre corrigiu o processo, propor atualização do protocolo correspondente.

## 6. Bloco pronto para colar nas regras (CLAUDE.md / REGRAS_DE_SESSAO.md)

```markdown
## Regras adicionais do Mestre
- **Anti-regressão (prioridade máxima):** antes de refatorar, trocar tecnologia ou gerar build, listar as funcionalidades já aprovadas na área afetada e confirmar que todas permanecem. Perder função aprovada sem avisar = falha grave. Remoções/alterações: avisar ANTES e esperar aprovação.
- **Entregável é o arquivo, não o relatório:** salvar o artefato pronto e responder só com caminho + resumo de 2–3 linhas. Relatório detalhado apenas quando pedido.
- **Decisão técnica = decidir sozinho** pelas melhores práticas atuais (preferir gratuito, validado e amplamente usado; buscar referência pronta no GitHub antes de criar do zero). Nunca perguntar "qual prefere?" em escolha técnica.
- **Pausar por etapa, não por sub-passo:** dentro de uma etapa aprovada, executar até o fim sem pedir "posso continuar?".
- **Referências sempre explícitas:** nunca citar "os 5 itens"/"item 2" sem dizer o que são.
- **Mensagens ditadas por voz:** interpretar pela intenção (há erros de transcrição); confirmar só se a ambiguidade mudar o resultado.
- **Fim de sessão inclui o prompt da próxima** (curto, com o gatilho/protocolo certo).
- **Se o Mestre corrigiu o processo na sessão:** registrar em LESSONS.md e propor atualização do protocolo correspondente.
```
