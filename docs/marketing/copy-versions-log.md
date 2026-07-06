# copy-versions-log.md — Registro de Versões e Testes A/B de Copy

> **Versão 1.0 · 2026-07-06**
> Este log registra as variações de copy propostas, as notas da auditoria interna e os resultados dos experimentos A/B quando rodados em produção.

---

## Histórico de Testes e Variações

### Bloco de Pior Nota da Auditoria: Bloco 6 (Provas / Convite de Fundador) — Nota Base: 6.0/10

| Data Proposta | ID do Teste | Elemento Testado | Detalhes da Variação | Nota Interna (0-10) | Status / Resultado |
|---|---|---|---|---|---|
| 2026-07-06 | `B6-VAR-ORIGINAL` | Headline e Storytelling do Bloco 6 | Versão original do convite de fundador focada apenas na ajuda de testar o app em troca de acesso grátis vago. | 6.0 / 10 | **Substituída** por não apresentar benefício financeiro claro e parecer cansativa. |
| 2026-07-06 | `B6-VAR-A` | Headline e Storytelling (Transparência Radical) | **Headline:** *"Não temos depoimentos inventados. Preferimos mostrar o código funcionando."*<br>**Foco:** Honestidade intelectual radical, explicando que o software é novo e por isso não tem depoimentos, convidando o operador a auditar por si mesmo usando a demo offline. | 8.0 / 10 | 🟢 **Livre para Teste A/B** (Foco em programadores pragmáticos). |
| 2026-07-06 | `B6-VAR-B` | Headline e Storytelling (Condição Financeira) | **Headline:** *"Garanta a sua licença de fundador com desconto definitivo pós-beta"*<br>**Foco:** Oferta direta comercial. Promete que quem fornecer feedback ativo ganha 50% de desconto vitalício na assinatura comercial ou desconto na compra da licença permanente. | 8.5 / 10 | 🟢 **Livre para Teste A/B** (Foco no Dono/Gestor da fábrica). |
| 2026-07-06 | `B6-VAR-C` | Headline e Storytelling (Co-Criação/Chão de Fábrica) | **Headline:** *"O primeiro editor de G-code moldado pelas fábricas brasileiras"*<br>**Foco:** Sentimento de comunidade. Explica que cada feedback de botão, snippet ou comportamento vai virar linha de código no software. | 8.0 / 10 | 🟢 **Livre para Teste A/B** (Foco em valorização profissional do operador). |

---

## Detalhes das Variações para Implementação

### Variação A (Transparência Radical)
> *"Ao contrário de softwares que usam depoimentos falsos ou compradores genéricos para convencer você, nós escolhemos o caminho do chão de fábrica: a honestidade técnica. O FlowNC é um programa novo. Não temos centenas de avaliações ainda, mas temos um software sólido que você pode rodar 100% offline e uma demo interativa que roda direto no seu navegador. Teste você mesmo e comprove os resultados sem correr riscos."*

### Variação B (Condição Financeira de Fundador)
> *"Quem entra no início ajuda a construir a base. Como testador do Beta, o seu feedback vale ouro. Em troca de nos ajudar a identificar bugs e sugerir snippets, garantimos a você o selo e a licença de Membro Fundador. Isso garante a maior redução de preço permanente já vista para quando o software for lançado oficialmente. É a sua chance de ter a tecnologia de lote na sua fábrica pela metade do preço futuro."*

### Variação C (Co-Criação/Chão de Fábrica)
> *"Os editores tradicionais foram feitos por empresas estrangeiras que nunca pisaram em uma ferramentaria brasileira. O FlowNC é diferente: ele está sendo programado em Joinville, ouvindo os operadores reais. Ao se cadastrar no Beta, você entra para o grupo de co-criadores. Aquele snippet de cabeçalho que você usa toda hora ou aquela função de conferência que facilitaria seu dia pode ser programada na nossa próxima atualização."*
