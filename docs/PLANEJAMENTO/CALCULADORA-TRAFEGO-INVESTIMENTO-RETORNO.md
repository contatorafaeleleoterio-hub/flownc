# Objetivo Futuro — Calculadora de Tráfego, Investimento e Retorno

> **Status:** Ideia / Protótipo Existente · **Prioridade:** Pós-lançamento v4.0
> **Protótipo de referência:** `flownc-calculadora-trafego-investimento-retorno.html`

---

## 1. O que é

Uma calculadora interativa de **funil de aquisição** para uso interno (painel administrativo do FlowNC), que responde três perguntas essenciais antes de investir em mídia paga:

1. **Quanto tráfego mandar?** — Visitantes necessários para atingir a meta de clientes.
2. **Quanto investir?** — Orçamento de mídia baseado no CPC médio e taxas de conversão.
3. **Quanto volta?** — Faturamento projetado, lucro líquido, ROI e CAC.

---

## 2. Funcionalidades do Protótipo

O arquivo HTML já implementa (em Vanilla JS, ~458 linhas):

| Funcionalidade | Descrição |
| :--- | :--- |
| **Dois modos de cálculo** | "Investir e ver o retorno" ↔ "Bater uma meta de faturamento" (toggle segmentado). |
| **Funil visual** | Barras horizontais animadas (Visitantes → Leads → Clientes) com porcentagens de conversão. |
| **Sliders de conversão** | Visitante → Lead (1–20%) e Lead → Cliente (1–50%), ajustáveis em tempo real. |
| **Modelo de cobrança** | Pagamento único (licença) ou Assinatura (mensal + retenção). |
| **Métricas calculadas** | Faturamento, Lucro líquido, ROI (%), CAC (R$), LTV (R$), Relação LTV:CAC. |
| **Indicador de saúde** | Semáforo visual (verde/amarelo/vermelho) com diagnóstico textual do funil. |
| **Acessibilidade** | `aria-live` para leitores de tela, `prefers-reduced-motion`, `focus-visible`. |

---

## 3. Por que é relevante

- **Decisão baseada em dados:** Antes de gastar em Google Ads / LinkedIn Ads, simular cenários com taxas reais de campanha.
- **Validação de preço:** Testar se o preço da licença (ex.: R$ 497) ou da assinatura (ex.: R$ 79/mês) gera ROI positivo com o CPC esperado.
- **Alinhamento com P2 (Página de Vendas):** Os números de conversão alimentam diretamente a copy de ROI e a calculadora interativa pública planejada no PLANO-02 (Sessão S5).

---

## 4. Caminho de Integração (Quando For Priorizado)

O protótipo foi desenhado para encaixar diretamente no painel do FlowNC (QWebEngineView), pois:

1. **Tokens visuais compatíveis** — Usa `--brand-blue`, `--accent-orange`, `--bg-surface`, etc., que já existem no Design System (`03-DESIGN-SYSTEM.html`).
2. **Zero dependências** — HTML + CSS + Vanilla JS inline, sem bibliotecas externas.
3. **Respeita `prefers-reduced-motion`** — Todas as transições são desativadas para usuários que preferem movimento reduzido.

### Passos estimados de integração:

1. **Portar tokens** — Substituir os hex hardcoded pelos tokens canônicos do Manual da Marca (PLANO-01), incluindo migração para a fonte Inter.
2. **Criar tela/gaveta no painel** — Adicionar como uma nova aba ou gaveta acessível pelo rail lateral do app.
3. **Conectar à ponte** — Se necessário, criar `@Slot` em `web_bridge.py` para salvar/carregar cenários de simulação em disco.
4. **Testes** — Validar cálculos matemáticos com pytest, verificar acessibilidade e performance (≥ 60fps).

---

## 5. Notas

- Este documento é apenas um **registro de objetivo futuro**. Não faz parte do escopo do lançamento v4.0.
- O protótipo HTML pode ser aberto diretamente no navegador para demonstração e testes.
- Quando for priorizado, deve seguir o fluxo canônico: **Manual da Marca → Contrato Visual → Bridge → Core**.
