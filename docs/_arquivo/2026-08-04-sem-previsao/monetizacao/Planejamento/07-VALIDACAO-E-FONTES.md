# Validação e Fontes — Protocolo PDAA

> **O que é este documento:** a base de evidência do protocolo. Explica de onde vêm as ideias do PDAA (com fontes reais, verificáveis), quais são os **modos de falha conhecidos** de sistemas assim, e o que fazer para mitigá-los. Serve para responder honestamente à pergunta "isso funciona mesmo?" — sem exagero de marketing.

---

## 1. De onde vem cada peça do método (fundamentação)

O PDAA não é uma invenção solta: ele combina três linhas de pesquisa já publicadas.

| Peça do PDAA | Origem na literatura | Fonte |
|---|---|---|
| **Arena / Lousa Compartilhada** (agentes leem e escrevem num arquivo central em vez de passar contexto pelo chat) | Arquitetura **Blackboard**, criada no sistema de reconhecimento de fala **Hearsay-II** (1971–1976) e formalizada depois. É o padrão clássico de "vários especialistas colaborando numa lousa comum". | Erman, Hayes-Roth, Lesser & Reddy (1980); Nii (1986), *The Blackboard Model of Problem Solving*, AI Magazine. |
| **Debate entre agentes** (Arquiteto propõe, outro contesta, ao longo de turnos) | **Multi-Agent Debate (MAD)**: várias instâncias de LLM propõem e debatem respostas por rodadas, o que melhora raciocínio e reduz alucinação em várias tarefas. | Du, Li, Torralba, Tenenbaum & Mordatch (2023/ICML 2024), *Improving Factuality and Reasoning in Language Models through Multiagent Debate*. |
| **Auditor / Red Teamer** (papel dedicado só a atacar e furar a proposta) | **Red Teaming** de modelos: usar um agente cuja função é encontrar falhas/ataques que a engenharia manual não acha. | Perez et al. (2022/EMNLP), *Red Teaming Language Models with Language Models*. |
| **Juiz que injeta caos e força a escolha difícil** (impede consenso preguiçoso) | Debate mediado por juiz combate a **Degeneração do Pensamento (Degeneration-of-Thought, DoT)** — a tendência do LLM de se apegar à primeira resposta e não gerar ideias novas. | Liang et al. (2023/EMNLP 2024), *Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate*. |

**Correção importante de honestidade:** o protocolo é *inspirado* e *apoiado* por essa literatura — não é uma técnica com garantia universal. Os ganhos de debate multiagente **dependem da tarefa** e nem sempre superam um único modelo forte bem instruído. O PDAA vale pelo processo (forçar contra-argumento, evidência e trade-offs explícitos), não por uma promessa de que "3 agentes sempre decidem melhor que 1".

---

## 2. Modos de falha conhecidos (e o que o PDAA faz contra cada um)

Estes são os riscos reais documentados de sistemas de debate/juiz com LLM. Para cada um: se o protocolo já protege, ou se depende de você.

| Risco | O que é, em linguagem simples | Mitigação |
|---|---|---|
| **Auto-preferência do Juiz** (*self-enhancement bias*) | Um LLM tende a preferir textos gerados por ele mesmo (ou por modelos parecidos). Se o Juiz for o mesmo modelo que o Arquiteto, ele pode "torcer" pela tese. Documentado por Zheng et al. (2023). | ✅ **Ação recomendada:** usar para o **Juiz um modelo diferente** do Arquiteto e do Auditor. Mitigação apontada pelo próprio estudo. |
| **Falso consenso / auto-concordância** (*sycophancy*) | Agentes do mesmo modelo tendem a concordar entre si para "agradar", em vez de discordar de verdade. | ✅ Parcial no protocolo: Auditor é **proibido de concordar** e obrigado a achar ≥1 falha por turno; Juiz caça *groupthink*. 🔶 Reforça-se usando **modelos diferentes por papel**. |
| **Viés de posição** (*position bias*) | O juiz-LLM pode favorecer o argumento que veio primeiro (ou por último), não o melhor. Zheng et al. (2023). | 🔶 Estar ciente. A ordem fixa de turnos e a exigência de âncora de evidência reduzem, mas não zeram. |
| **Viés de verbosidade** (*verbosity bias*) | O juiz-LLM tende a achar que o texto **mais longo** é o melhor. | ✅ O teto de 800 palavras/turno e a autoridade do Juiz de exigir reescrita condensada trabalham contra isso. |
| **Degeneração do pensamento** (DoT) | O modelo se apega à 1ª resposta e não explora alternativas. Liang et al. (2023). | ✅ É justamente o que o Auditor + a Injeção de Caos do Juiz combatem. Ponto forte do desenho. |
| **Alucinação de precedentes** | O Auditor precisa citar "empresa X tentou e falhou" ou benchmarks; um LLM **offline inventa** esses casos com cara de verdade, e o Juiz (também LLM) pode não pegar. | 🔶 **Depende de você.** O protocolo manda marcar dado sem fonte como `⚠️ DADO NÃO VERIFICADO` / `[PREMISSA ASSUMIDA]`, mas isso é só um rótulo. Ver §3. |

---

## 3. Recomendações práticas derivadas

1. **Juiz = modelo diferente dos debatedores.** É a mitigação mais barata e de maior impacto (contra auto-preferência e falso consenso). Idealmente Arquiteto e Auditor também de modelos distintos entre si.
2. **O humano confere os números-chave do Dossiê antes de decidir.** Todo precedente de mercado, benchmark ou estatística que sobreviver ao debate deve ser tratado como **hipótese** até você verificar a fonte. Um debate bem-feito sobre dados inventados ainda é uma decisão sobre dados inventados.
3. **Opcional: dar acesso à web a pelo menos um agente** (ou ao Juiz) para verificar precedentes citados. Sem isso, o "fact-check estrutural" do Juiz é lógico, não factual.
4. **Semear o contexto com evidência real** (feito no `05-ARENA-DE-DEBATE.md`) reduz a superfície de alucinação: quanto mais o debate parte de fatos com fonte, menos ele precisa inventar.

---

## 4. Fontes

- Du, Y., Li, S., Torralba, A., Tenenbaum, J. B., & Mordatch, I. (2023). *Improving Factuality and Reasoning in Language Models through Multiagent Debate.* arXiv:2305.14325 (ICML 2024). https://arxiv.org/abs/2305.14325
- Liang, T. et al. (2023). *Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate.* arXiv:2305.19118 (EMNLP 2024). https://aclanthology.org/2024.emnlp-main.992/
- Zheng, L. et al. (2023). *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.* arXiv:2306.05685 (NeurIPS 2023). https://arxiv.org/pdf/2306.05685
- Perez, E. et al. (2022). *Red Teaming Language Models with Language Models.* EMNLP 2022. https://aclanthology.org/2022.emnlp-main.225/
- Nii, H. P. (1986). *The Blackboard Model of Problem Solving and the Evolution of Blackboard Architectures.* AI Magazine 7(2). https://onlinelibrary.wiley.com/doi/abs/10.1609/aimag.v7i2.537
- Erman, L. D., Hayes-Roth, F., Lesser, V. R., & Reddy, D. R. (1980). *The Hearsay-II Speech-Understanding System.* ACM Computing Surveys 12(2).

*Fontes consultadas em 2026-07-22. As afirmações sobre vantagens de debate multiagente valem para as tarefas testadas nesses trabalhos; generalização para decisões de negócio é uma extrapolação razoável, não um resultado provado.*
