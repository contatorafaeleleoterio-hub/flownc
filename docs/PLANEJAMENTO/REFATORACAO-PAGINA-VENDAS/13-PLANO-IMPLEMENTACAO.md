# Etapa 13 — Plano de Implementação

**Criado:** 2026-07-09 · **Etapa 13/14** · **Status:** produzido — aguarda gate "pode seguir".
**Base:** `07-VERSOES-ABC.md` (públicos, hipóteses, medição, dupla de estreia) + `08/09/10` (estruturas) + `11-ELEMENTOS-VISUAIS.md` (ativos) + `12-COMPONENTES.md` (camada de componentes).
**Escopo:** **como** construir e publicar a página de aquisição — sessões de build em sandbox, arquitetura de arquivos, medição e critérios de publicação. **Sem construir nada ainda** — a construção começa após o gate final (etapa 14) e cada texto passa pelo contrato `docs/marketing/01-COPY-PAGINA.md`.

> **PIVÔ 2026-07-10 — PÁGINA STORYTELLING ÚNICA.** O Mestre decidiu: a aquisição é **uma página só**,
> seguindo o arco narrativo D1→D7 do Cenário 1 (`14-COPY-DOIS-CENARIOS.md`, variações ⭐ aprovadas).
> O modelo A/B/C (3 versões concorrentes) fica **congelado**. Onde este doc fala em `a/b/c.html`,
> roteamento por versão e "dupla de estreia", leia-se **uma única `index.html`** sem split.
> Seções afetadas anotadas abaixo com ⟳.

> Regra-mestra: **produção intocada durante todo o build.** A página atual (`site/`) segue no ar capturando leads. Tudo nasce em **sandbox** e só sobe após critério de publicação cumprido.

---

## 1. Arquitetura de arquivos (sandbox)

Sandbox isolado, sem tocar em `site/` até a publicação:

```
site/v3/
  assets/
    css/tokens.css        # :root do DS 02 (colar íntegro)
    css/components.css     # camada única — os componentes da etapa 12
    css/sections.css       # estilos dos beats D1–D7
    img/                    # WebP @1x/@2x (ativos da etapa 11)
    js/form.js             # C-FORM (mesmo endpoint de leads em produção)
    js/demo.js             # C-DEMO (modal)
  index.html               # ⟳ página única, arco D1→D7 (copy ⭐ do Cenário 1)
```

⟳ **Página única:** não há mais `a/b/c.html`. `index.html` é a composição na ordem do arco Storytelling
(D1 Herói → D2 Dor → D3 Custo → D4 Virada → D5 Revelação → D6 Prova+Oferta → D7 Fechamento).
Os componentes da etapa 12 seguem valendo como **camada única** reutilizável.

---

## 2. Sessões de build (ordem de dependência)

Uma sessão = uma responsabilidade, com gate "pode seguir" ao fim (regra global).

| # | Sessão | Entrega | Depende de |
|---|---|---|---|
| **S1** | Fundação | `tokens.css` + reset + grid + `C-SECTION`/`C-EYEBROW` | DS 02 |
| **S2** | Componentes-núcleo | `components.css`: CTAs, C-CARD, C-SHOT, C-SVG, C-BADGE, C-FOOTER, C-HEADER | S1 |
| **S3** | C-FORM | formulário + `form.js` ligado ao endpoint de leads real (com gravação da versão A/B/C) | S2 + infra D1 |
| **S4** | Beats de leitura | ⟳ D2 Dor, D3 Custo, D5 Revelação (C-CARD/C-TABLE), D6 Prova+Oferta (C-ACCORDION/SmartScreen + C-BADGE privacidade + C-FORM), FAQ (C-ACCORDION) | S2 + S3 |
| **S5** | Herói + Fechamento | ⟳ D1 e D7 com a imagem-líder única | S2 |
| **S6** | C-DEMO | `demo.js` — modal | S2 |
| **S7** | Composição da página | ⟳ monta `index.html` na ordem do arco D1→D7 + injeta copy ⭐ aprovada | S1–S6 + copy no contrato 01 |
| **S8** | QA + performance | a11y, contraste 4.5:1, LCP, CLS, mobile, reduced-motion; imagens WebP @2x/@1x | S7 |

**Ativos visuais (etapa 11)** entram em paralelo a S4–S6 conforme fichados no `03-SPEC` (lacunas: ROI-03, DOR-01, COMP-01/02, DEMO-01, FIM-01, FORM-01).

---

## 3. Roteamento ⟳ (página única)

Sem A/B/C: a página de aquisição é uma URL só (`index.html`), sem split, sem variante no-index.
O `C-FORM` continua gravando o lead no D1 (mesmo endpoint em produção). Sem flicker, sem canônico
concorrente. *(O maquinário A/B/C — URLs por versão, dupla de estreia — fica congelado; se um dia
voltar, a camada de componentes única já suporta.)*

---

## 4. Medição ⟳ (página única)

| Métrica | Tipo | Fonte |
|---|---|---|
| Download/lead iniciado | **primária** | D1 (contador próprio) |
| Conclusão do formulário | secundária | D1 |
| Abertura da demo | secundária | evento → D1 |
| Profundidade de scroll (até D5) | secundária | Cloudflare Web Analytics (sem cookie) |

Sem teste comparativo: mede-se a taxa absoluta da página contra a atual (`site/`) antes de trocar.
Sem cookies/pixel de terceiros (privacidade = argumento do próprio produto).

---

## 5. Critérios de publicação (gate para sair do sandbox)

Só sobe para produção quando **todos** verdes:
1. Copy de todos os blocos **aprovada e registrada** no contrato `docs/marketing/01-COPY-PAGINA.md`.
2. Zero pendência de honestidade: nenhum número inventado; ROI sem fixar "5h" até o **Alerta nº 1**; sem depoimento/rosto falso; sem dark mode/linter/tradução como prontos.
3. QA S8 verde: a11y, contraste, LCP da imagem-líder, CLS, mobile, reduced-motion.
4. `C-FORM` gravando lead + versão no D1 em ambiente real (teste de ponta a ponta).
5. Deploy pela raiz `site/` na branch `master` (senão sai sem Functions/D1 — memória de deploy) — ⟳ a página única substitui a página atual; a antiga é arquivada.

---

## 6. Riscos e mitigação

| Risco | Mitigação |
|---|---|
| Tocar produção sem querer | sandbox `site/v3/` isolado; publicação só no gate final |
| Deploy quebrar captura de leads | testar `C-FORM` ponta a ponta antes; publicar da raiz `site/` |
| Números direcionais viram promessa | disclaimer visual até o Alerta nº 1 (regra 11 §4) |
| Divergência DS↔build | `tokens.css` = cópia íntegra do `:root` do DS 02 |

---

## Registro
- **Concluído:** etapa 13 — arquitetura sandbox, 8 sessões de build, roteamento, medição e critérios de publicação.
- **Próxima:** etapa 14 — gate final da frente (revisão do conjunto 03–13 com o Mestre + liberação para execução).
- **Pendências do Mestre (bloqueiam publicação, não o build):** Alerta nº 1 (número de tempo); qual dupla estreia; valores fresa/hora-máquina; condição de fundador/preço pós-beta.

### Changelog
- **2026-07-10 (v2):** PIVÔ página Storytelling única — A/B/C congelado; `a/b/c.html`→`index.html` (arco D1→D7); §3 roteamento e §4 medição reescritas sem split; blocos BL→beats D; risco "3 braços" removido.
- **2026-07-09 (v1.1):** revisão — BL7 Oferta adicionado a S4 (estava órfão: S3 cobria só C-FORM, S4 pulava BL7); dependência S4→S3 explicitada; C-SVG adicionado a S2 (faltava dos 15 componentes).
- **2026-07-09 (v1):** plano de implementação criado (etapa 13 da frente).
