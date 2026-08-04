# PDAA — Protocolo de Decisão Adversarial Arbitrada (Multiagente V2, Padrão Blackboard)

## 1. O Padrão de Orquestração: "Blackboard" (Lousa Compartilhada)

Uma abordagem consolidada na literatura de Sistemas Multiagentes (MAS) para evitar que agentes se percam no histórico do chat e dependam do humano para mover informações é o **Padrão Blackboard (Lousa Compartilhada / Arena)** — originado no sistema Hearsay-II (Erman et al., 1980) e formalizado por Nii (1986). A camada adversarial (Arquiteto × Auditor, arbitrada pelo Juiz) apoia-se em trabalhos recentes de debate multiagente entre LLMs e red teaming. **Fundamentação completa, fontes verificáveis e modos de falha conhecidos: ver `07-VALIDACAO-E-FONTES.md`.**

Nesta arquitetura:
1. **O Humano (Orquestrador):** Não precisa copiar e colar argumentos. O humano atua apenas como o "gatilho", dizendo "Iniciar" ou chamando o agente pelo nome.
2. **A Arena (`05-ARENA-DE-DEBATE.md`):** É o arquivo central, a única fonte de verdade. Ele contém o estado atual, as regras e todo o histórico estruturado.
3. **Os Agentes (Autonomia de Arquivo):** Cada agente possui ferramentas de leitura/escrita. Ao serem acionados, eles leem a Arena, identificam se é o turno deles, injetam a resposta *diretamente no arquivo* e informam o Humano sobre quem deve ser chamado a seguir.

Isso elimina a falha de contexto, impede a alucinação de prompt e automatiza a governança.

## 2. Atores Necessários (Os Especialistas)
*   **[Arquiteto / Inovador]**: Otimiza para valor, receita, agressividade. Gera a proposta.
*   **[Auditor / Red Teamer]**: Otimiza para redução de risco. Tenta destruir a proposta.
*   **[O Juiz / Árbitro Ativo]**: Diretor do processo, injeta caos e escreve o Dossiê Final.

---

## 3. Fluxo de Fases na Arena de Debate

O cabeçalho do arquivo `05-ARENA-DE-DEBATE.md` controla o estado. O fluxo ocorre assim:

*   **Fase 1: Tese (Início)**
    *   *Humano preenche o contexto e invoca o Arquiteto.*
    *   *Ação:* Arquiteto lê, escreve a "Tese Central" no arquivo. Atualiza o estado para FASE ATUAL: 2 e PRÓXIMO A AGIR: Auditor.
*   **Fase 2: Red Teaming (Ataque)**
    *   *Humano invoca o Auditor.*
    *   *Ação:* Auditor lê a Tese, escreve o "Relatório de Vulnerabilidade" no arquivo. Atualiza para FASE ATUAL: 3a e PRÓXIMO A AGIR: Juiz.
*   **Fase 3a: Deliberação do Juiz**
    *   *Humano invoca o Juiz.*
    *   *Ação:* O Juiz avalia o ataque do Auditor, escreve sua deliberação e intima o Arquiteto a [REFUTAR], [CORRIGIR], [ABSORVER] ou [PIVOTAR]. Atualiza Arena para FASE ATUAL: 3b e PRÓXIMO A AGIR: Arquiteto.
*   **Fase 3b: Defesa do Arquiteto**
    *   *Humano invoca o Arquiteto.*
    *   *Ação:* O Arquiteto lê a deliberação do Juiz e escreve sua defesa usando obrigatoriamente uma das tags ([REFUTAR], [CORRIGIR], [ABSORVER] ou [PIVOTAR]) **e responde as 2 perguntas fechadas (sim/não) do Auditor**. Atualiza para FASE ATUAL: 4a e PRÓXIMO A AGIR: Juiz.
*   **Fase 4a: Injeção de Caos (Juiz)**
    *   *Humano invoca o Juiz.*
    *   *Ação:* O Juiz injeta 3 cenários extremos cobrindo categorias distintas (ameaça competitiva, mudança de mercado, falha operacional/técnica). Atualiza para FASE ATUAL: 4b e PRÓXIMO A AGIR: Arquiteto.
*   **Fase 4b: Resposta do Arquiteto ao Caos**
    *   *Humano invoca o Arquiteto.*
    *   *Ação:* O Arquiteto lê os cenários de caos e escreve sua resposta curta (máx. 5 linhas por cenário). Atualiza para FASE ATUAL: 4c e PRÓXIMO A AGIR: Auditor.
*   **Fase 4c: Resposta do Auditor ao Caos**
    *   *Humano invoca o Auditor.*
    *   *Ação:* O Auditor lê os cenários de caos e a resposta do Arquiteto, e escreve sua resposta curta (máx. 5 linhas por cenário). Atualiza para FASE ATUAL: 5 e PRÓXIMO A AGIR: Juiz.
*   **Fase 5: Dossiê Final (Síntese)**
    *   *Humano invoca o Juiz.*
    *   *Ação:* O Juiz bloqueia a Arena. Ele consolida o Dossiê Final de Trade-offs. Avisa o humano: "Debate encerrado. Leia a decisão na Arena."

---

## 4. Como Inicializar o Sistema
1. Preencha o `[CONTEXTO DA DECISÃO]` no arquivo `05-ARENA-DE-DEBATE.md`.
2. Abra o chat com a IA (com os prompts de sistema devidamente configurados ou em sessões de Agentes separadas) e digite simplesmente: **"Iniciar"**.
3. Siga as ordens de convocação que o Agente deixar no chat.

---

## 5. Limites Operacionais
- **Tamanho máximo por turno:** 800 palavras. O Juiz tem autoridade para rejeitar e exigir reescrita condensada.
- **Tamanho máximo da Arena:** ~7.000 palavras (teto compatível com 8 turnos de até 800 palavras). Se aproximar do limite, o Juiz deve condensar fases anteriores em resumos de 3 linhas antes de prosseguir.
- **Máximo de iterações por fase:** 2 idas-e-voltas. Se após 2 tentativas o impasse persistir, o Juiz registra como "vulnerabilidade confirmada não resolvida" e avança.
