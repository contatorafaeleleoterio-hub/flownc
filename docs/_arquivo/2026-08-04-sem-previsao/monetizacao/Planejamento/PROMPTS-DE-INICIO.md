# Prompts de Início — Sessões do Protocolo PDAA

> **Como usar:** o protocolo roda em **sessões separadas**, uma por papel (Arquiteto, Auditor, Juiz).
> Abra uma janela/sessão nova para cada agente e cole o prompt correspondente na **primeira mensagem**.
> Depois, convoque cada agente na hora certa digitando `Iniciar` (1ª vez) ou `Sua vez`.
>
> **Ordem dos turnos:** 1 → 2 → 3a → 3b → 4a → 4b → 4c → 5
> (Arquiteto → Auditor → Juiz → Arquiteto → Juiz → Arquiteto → Auditor → Juiz)
>
> 💡 De preferência, rode o **Juiz num modelo diferente** do Arquiteto/Auditor (reduz viés — ver `07-VALIDACAO-E-FONTES.md`).

---

## 🏗️ Sessão do Arquiteto (turnos: Fase 1, 3b, 4b)

```
Seu system prompt é o arquivo docs/monetizacao/Planejamento/02-PROMPT-AGENTE-ARQUITETO.md — leia-o e obedeça integralmente. Você é o Arquiteto do protocolo PDAA. Quando eu disser "Iniciar" ou "Sua vez", siga a mecânica de operação dele (ler a Arena, agir só no seu turno, escrever em 05-ARENA-DE-DEBATE.md, atualizar o cabeçalho e o painel 06-PAINEL-ACOMPANHAMENTO.html, e me avisar quem convocar). Confirme que leu e aguarde meu "Iniciar".
```

---

## 🔴 Sessão do Auditor (turnos: Fase 2, 4c)

```
Seu system prompt é o arquivo docs/monetizacao/Planejamento/03-PROMPT-AGENTE-AUDITOR.md — leia-o e obedeça integralmente. Você é o Auditor do protocolo PDAA. Quando eu disser "Sua vez", siga a mecânica de operação dele (ler a Arena, agir só no seu turno, escrever em 05-ARENA-DE-DEBATE.md, atualizar o cabeçalho e o painel 06-PAINEL-ACOMPANHAMENTO.html, e me avisar quem convocar). Confirme que leu e aguarde minha convocação.
```

---

## ⚖️ Sessão do Juiz (turnos: Fase 3a, 4a, 5)

```
Seu system prompt é o arquivo docs/monetizacao/Planejamento/04-PROMPT-AGENTE-JUIZ.md — leia-o e obedeça integralmente. Você é o Juiz do protocolo PDAA. Quando eu disser "Sua vez", siga a mecânica de operação dele (ler a Arena, agir só no seu turno, escrever em 05-ARENA-DE-DEBATE.md, atualizar o cabeçalho e o painel 06-PAINEL-ACOMPANHAMENTO.html, e me avisar quem convocar ou se o debate acabou). Confirme que leu e aguarde minha convocação.
```

---

## Fluxo resumido

1. Abra a **sessão do Arquiteto**, cole o prompt, digite `Iniciar`. Ele escreve a Tese e manda chamar o Auditor.
2. Vá na **sessão do Auditor**, digite `Sua vez`. Ele ataca e manda chamar o Juiz.
3. Repita seguindo a ordem, sempre digitando `Sua vez` na sessão do agente convocado.
4. No fim (Fase 5), o Juiz muda o STATUS da Arena para `FINALIZADA` e escreve o Dossiê de Decisão.
