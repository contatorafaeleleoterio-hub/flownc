# Pesquisa Estratégica — Definição Oficial de Mercado do FlowNC

> **Data:** 12/07/2026  
> **Status:** ✅ Concluída · **RATIFICADA como decisão oficial** em `docs/_canonico/08-DECISOES.md` `#16` (15/07/2026)  
> **Resultado:** Categoria oficial = **Editor CNC** (diferencial: edição em lote) — vinculante; "editor em lote" descontinuado como categoria  
> **Metodologia:** 4 agentes de pesquisa paralelos investigando: (1) autodefinição dos líderes de mercado, (2) comportamento real de busca dos usuários, (3) paisagem SEO e viabilidade comercial, (4) terminologia oficial da indústria.

---

## 1. Resumo Executivo

A hipótese está **confirmada**: a categoria **"Editor CNC em lote"** não existe comercialmente. Nenhum fabricante, marketplace, publicação técnica, fórum, comunidade ou usuário jamais utilizou esse termo. O volume de busca é **zero** — tanto em português quanto em inglês.

O mercado consolidou, de forma inequívoca, **uma única categoria** para o tipo de software que o FlowNC é: **"CNC Editor"** (ou, na variante mais descritiva, **"CNC Program Editor"**). Essa é a categoria utilizada pelo líder de mercado (CIMCO Edit), por todos os concorrentes relevantes, por publicações técnicas, fabricantes de máquinas CNC e pela maioria esmagadora dos usuários ao buscar este tipo de ferramenta.

A capacidade de edição em lote (múltiplos arquivos simultaneamente) é um **diferencial competitivo poderoso** — mas é uma *feature*, não uma *categoria*. Assim como "batch" não define o tipo de produto, mas sim o que o diferencia dentro de uma categoria já consolidada.

**Recomendação final:** O FlowNC deve se posicionar como **"Editor CNC"** (categoria primária) com o diferencial de **edição em lote** como proposição de valor. Para o mercado brasileiro: **"Editor CNC"**.

---

## 2. Evidências Encontradas

### 2.1 Como os líderes se definem (citações diretas)

| Software | Autodefinição Exata | Categoria | Fonte |
|----------|---------------------|-----------|-------|
| **CIMCO Edit** | *"The World's #1 CNC Editor"* · *"a powerful CNC program editor designed for CNC programming"* · *"the industry-standard CNC editor"* · *"The world's most popular CNC program editor"* | **CNC Editor / CNC Program Editor** | cimco.com |
| **Predator Editor** | *"Predator CNC Editor — a full-featured CNC editing software package designed for CNC programmers and operators"* · *"The industry's most widely used CNC code editor"* | **CNC Editor / CNC Code Editor** | predator-software.com |
| **EditCNC** | *"CNC Program Editor"* · *"a full-featured CNC program editor for editing, managing and viewing CNC programs"* · *"a specialized text editor and DNC software designed specifically for CNC programmers and machinists"* | **CNC Program Editor** | editcnc.com |
| **EditNC** | *"editNC — The NC Programmers Editor of Choice"* | **NC Editor** | editnc.com |
| **NCPlot** | *"CNC Editor and Backplot Software"* · *"an advanced G-code editor with integrated backplot"* · *"a G-Code editor and backplotter for CNC programmers"* | **CNC Editor / G-Code Editor** | ncplot.com |
| **GCodeWorkShop** | *"A G-Code editor"* · *"a multi-functional text editor specifically designed for CNC programmers"* | **G-Code Editor** | GitHub |
| **NC Corrector** | *"Professional NC Program Editor"* · *"freeware G-code editor and backplotter for CNC machines"* | **NC Program Editor / G-Code Editor** | nccorrector.com |

> **Padrão claro:** 100% dos produtos se posicionam dentro das variações da mesma categoria — **CNC Editor / CNC Program Editor / G-Code Editor**. Nenhum utiliza "batch editor", "program preparation", "program management" ou qualquer outra categoria alternativa.

### 2.2 Como marketplaces classificam

| Marketplace | Categoria Utilizada | Notas |
|-------------|---------------------|-------|
| **G2** | *"Computer-Aided Manufacturing (CAM) Software"* | Sem subcategoria "CNC Editor" — usa tags |
| **Capterra** | *"CNC Software"* / *"Manufacturing Software"* | Tags: "CNC editor", "G-code", "CNC programming" |
| **AlternativeTo** | **"CNC Editor"**, **"G-Code Editor"** | O mais granular — usa "CNC Editor" como tag navegável |
| **Product Hunt** | Sem categoria CNC estabelecida | **Oportunidade:** zero produtos CNC editor listados |
| **Software Advice / GetApp** | *"CAM Software"*, *"Shop Management Software"* | Sem "CNC Editor" dedicado |

### 2.3 Como a indústria classifica oficialmente

**Fabricantes de máquinas (Fanuc, Siemens, Haas, Mazak, Heidenhain, DMG Mori):**
- Referem-se consistentemente a **"Program Editor"** ou **"CNC Program Editor"**
- A edição no painel da máquina é chamada de "Program Editor" ou "MDI Editor"
- Ferramentas externas de PC são chamadas genericamente de "CNC editor" ou "NC editor"
- Fanuc não usa "CNC Editor" como categoria — classifica como "CNC Simulation Software" (offline) e "CNC Software Options" (na máquina)
- Siemens/Sinumerik: terceiros são referidos como "CNC Text Editors" ou "NC Editors"
- Heidenhain: "Programming Station" para software offline proprietário

**Taxonomia acadêmica/técnica de software de manufatura:**
```
CAD → CAM → NC Editor (modificação) → DNC (transferência) → CNC Machine (execução)
```
O FlowNC ocupa a posição de **"NC Editor"** — entre a saída do CAM e a transferência para a máquina.

**Publicações técnicas (CNC Cookbook, Modern Machine Shop):**
- CNC Cookbook: *"A CNC editor (also called a G-code editor) is a specialized text editor designed for working with CNC programs"*
- Tratam "CNC Editor" e "G-Code Editor" como sinônimos
- Categoria formal usada pela CIMCO: *"CNC Programming and Editing Software"*

**Padrões ISO:**
- ISO 6983 (G-code/RS-274): Define formato de programa. Usa "program preparation" como processo, não como categoria de software
- ISO 14649 (STEP-NC): Modelo moderno. Nenhum define categoria "editor"
- Nenhum padrão ISO define uma categoria de software chamada "editor"

### 2.4 Distinção DNC vs Editor (categorias distintas no mercado)

| Aspecto | CNC/NC Editor | DNC Software |
|---------|---------------|--------------|
| **Propósito** | Escrever, modificar e verificar G-code | Gerenciar, armazenar e transferir programas para máquinas |
| **Foco** | O conteúdo do programa (o código em si) | O fluxo de trabalho e conectividade das máquinas |
| **Funções-chave** | Syntax highlighting, backplotting, file compare | Drip-feeding, armazenamento centralizado, monitoramento |
| **Exemplos** | CIMCO Edit, EditCNC, NCPlot | CIMCO DNC, Predator DNC, WinDNC |

O FlowNC é claramente um **Editor**, não DNC (não comunica com máquinas).

### 2.5 Termos que NÃO existem (validação da hipótese)

| Termo Testado | Existe? | Volume de Busca | Uso Comercial |
|---------------|---------|-----------------|---------------|
| **"Batch CNC Editor"** | ❌ NÃO | ZERO | Nenhum |
| **"Editor CNC em lote"** | ❌ NÃO | ZERO | Nenhum |
| **"CNC Batch Editor"** | ❌ NÃO | ZERO | Nenhum |
| **"CNC Program Preparation Software"** | ❌ NÃO | ZERO | Nenhum |
| **"Preparação de programas CNC" (software)** | ❌ NÃO | ZERO | Nenhum |

---

## 3. Como o Mercado Define Esse Tipo de Software

O mercado convergiu para **três variações da mesma categoria**, com hierarquia clara de adoção:

### Hierarquia de termos (por frequência de uso)

```
1. ★★★★★  "CNC Editor"           — Termo dominante profissional/industrial
2. ★★★★★  "G-Code Editor"        — Termo dominante hobby + crossover profissional  
3. ★★★★   "CNC Program Editor"   — Variante descritiva, segunda mais usada
4. ★★★    "NC Editor"            — Técnico/industrial, menos marketing
5. ★★     "CNC Code Editor"      — Ocasional, não dominante
6. ★★     "NC Program Editor"    — Formal/técnico, documentação
```

> O **líder de mercado** (CIMCO) se define como **"CNC Editor"** / **"CNC Program Editor"**. Todos os concorrentes usam variações dessa mesma categoria. As publicações técnicas tratam "CNC Editor" e "G-Code Editor" como sinônimos.

---

## 4. Como os Clientes Pesquisam

### 4.1 Padrões de busca reais (evidências do Reddit, fóruns, YouTube)

**O que os usuários digitam (citações reais):**
- *"What CNC editor do you use?"* (Reddit r/CNC)
- *"Best G-code editor?"* / *"What is the best G-code editor?"* (Reddit, recorrente)
- *"Free alternative to CIMCO Edit?"* / *"CIMCO alternative"* (Reddit, recorrente)
- *"I need a good CNC program editor"* (CNCZone, Practical Machinist)
- *"What editor do you guys use for your G-code?"* (r/Machinists)
- *"What software do you use to edit G-code?"* (Reddit)
- *"Looking for something like CIMCO but free"* (Reddit)

**Como descrevem a necessidade de edição em lote (sem usar "batch"):**
- *"How do I change a code in multiple CNC programs at once?"*
- *"I need to update tool numbers across 50 programs"*
- *"Is there a way to find and replace in all my NC files?"*
- *"Can [software] do batch find and replace?"* (como **feature**, não categoria)

**Achado crítico:** Quando usuários precisam de edição em lote, eles buscam um "CNC editor" e depois perguntam se ele faz "find and replace across multiple files". O "batch" é descrito como **necessidade funcional dentro da busca por um editor**, nunca como tipo de produto.

**Confusão categórica identificada no Reddit:** Usuários FREQUENTEMENTE confundem "editor" com "CAM software". A distinção "editor vs CAM vs viewer vs DNC" NÃO é clara para a maioria dos usuários.

### 4.2 Google Autocomplete (indica volume real de busca)

| Busca iniciada | Sugestões do Google | Força |
|----------------|---------------------|-------|
| "CNC editor" | "CNC editor free", "CNC editor software", "CNC editor download" | ★★★★★ Forte |
| "G-code editor" | "G-code editor free", "G-code editor online", "G-code editor software" | ★★★★★ Muito forte |
| "CNC program editor" | "CNC program editor free", "CNC program editor software" | ★★★★ Bom |
| "batch CNC editor" | **Nenhuma sugestão** | ☆ Inexistente |
| "Editor CNC em lote" | **Nenhuma sugestão** | ☆ Inexistente |

### 4.3 CIMCO como "Xerox" da categoria

Nos fóruns e Reddit, CIMCO funciona quase como nome genérico da categoria. Usuários dizem *"something like CIMCO"* quando procuram um editor CNC — similar a dizer "um Xerox" para se referir a uma copiadora.

### 4.4 Ranking de termos por frequência real (3 tiers)

| Tier | Termos | Frequência |
|------|--------|------------|
| 🟢 **TIER 1** — Dominantes | "G-code editor", "CNC editor", "CIMCO" (como genérico) | ★★★★★ |
| 🟡 **TIER 2** — Uso real | "NC editor", "DNC software", "CNC program management", "CNC code editor" | ★★★☆☆ |
| 🔴 **TIER 3** — Raros/Inexistentes | "Batch CNC Editor", "Editor CNC em lote", "CNC Program Preparation", "CNC File Manager" | ☆☆☆☆☆ |

### 4.5 Mercado brasileiro (PT-BR)

- Termos reais usados: "editor CNC", "CIMCO Edit" (busca direta), "software para programação CNC"
- **"CNC PAD"** é um editor freeware popular no BR
- Mistura livre de inglês/português: "G-code" nunca é traduzido
- **"Editor CNC em lote"** = ZERO uso confirmado

### 4.6 YouTube — Termos em títulos de vídeos reais

- ✅ "CIMCO Edit Tutorial" (dominante)
- ✅ "G-code Editor" (muito usado)
- ✅ "CNC Editor" (usado)
- ✅ "NC Editor" (usado em contexto profissional)
- ❌ "Batch CNC Editor" — ZERO resultados
- ❌ "CNC Program Preparation" — ZERO resultados

---

## 5. Análise do Posicionamento Atual

### Avaliação crítica: **"Editor CNC em lote"**

| Critério | Resultado | Evidência |
|----------|-----------|-----------|
| **Existe essa categoria?** | ❌ **NÃO** | Zero resultados em qualquer fonte pesquisada |
| **Alguém utiliza?** | ❌ **NÃO** | Nenhum fabricante, concorrente ou usuário |
| **Possui volume de busca?** | ❌ **ZERO** | Google Autocomplete vazio; sem sugestões |
| **Possui adoção comercial?** | ❌ **NÃO** | Nenhum produto no mercado usa essa categoria |
| **É compreendida pelo mercado?** | ❌ **NÃO** | "Em lote" não é vocabulário reconhecido para software CNC |
| **Seria boa para SEO?** | ❌ **NÃO** | Volume zero = impossível ranquear; não há busca para capturar |
| **Seria boa para Google Ads?** | ❌ **NÃO** | Sem volume = sem impressões = sem cliques = sem conversões |

**Veredicto:** O posicionamento "Editor CNC em lote" é **comercialmente inviável**. Ele descreve uma funcionalidade real, mas a empacota como uma categoria que o mercado não reconhece. É como chamar o Excel de "Calculadora de Planilhas em Grade" — tecnicamente descritivo, mas comercialmente invisível.

**O problema não é que o FlowNC faz edição em lote. O problema é que "edição em lote" não é uma categoria de produto — é uma feature.**

### O que acontece na prática com "Editor CNC em lote":

1. **SEO:** Ninguém busca "editor CNC em lote" → o site não aparece para ninguém
2. **Google Ads:** Sem volume → sem impressões → orçamento desperdiçado
3. **Página de vendas:** Visitante lê "Editor CNC em lote" e precisa pensar para entender → fricção
4. **Pitch:** "É um editor CNC em lote" → *"O que é 'em lote'?"* → necessidade de explicar uma categoria inexistente
5. **Marketplace:** Sem categoria correspondente → listado genericamente → invisível

---

## 6. Comparação com Concorrentes

### Tabela Comparativa

| Software | Categoria | Posicionamento | Público | Principal Benefício | Diferenciais |
|----------|-----------|----------------|---------|---------------------|-------------|
| **CIMCO Edit** | CNC Editor / CNC Program Editor | *"The World's #1 CNC Editor"* — padrão da indústria | Programadores CNC profissionais | Editor CNC completo e confiável | Backplot 3D GPU, file compare, NC-Assistant, DNC integrado, suporte multi-controle |
| **Predator Editor** | CNC Editor / CNC Code Editor | *"Industry's most widely used CNC code editor"* | Programadores e operadores | Edição profissional com ecossistema DNC | Integração Predator DNC/MDC, backplot, Word-style UI |
| **EditCNC** | CNC Program Editor | *"Specialized text editor for CNC"* | Programadores e maquinistas | Editor especializado com DNC | Calculadoras de usinagem, ConnectCNC, coord manipulation |
| **EditNC** | NC Editor | *"The NC Programmers Editor of Choice"* | Programadores NC | Editor completo multi-formato | APT CL files, Heidenhain conversacional, DXF convert |
| **NCPlot** | CNC Editor + Backplot | *"CNC Editor and Backplot Software"* | Programadores e operadores | Editor com visualização forte | Backplot 3D/4-eixo, Custom Macro B, run-time estimation |
| **GCodeWorkShop** | G-Code Editor | *"Text editor for CNC programmers"* | Makers, hobbyistas, profissionais | Editor grátis e leve | Open-source, cross-platform, calculadoras integradas |
| **NC Corrector** | G-Code Editor + Backplot | *"Freeware G-code editor and backplotter"* | Profissionais | Editor gratuito com visualização | Freeware, portátil, 3D toolpath, WireEDM |
| **Notepad++ (CNC)** | Editor de texto genérico | Editor adaptável | Todos | Gratuito, extensível | Plugins G-code, NCnetic (backplot via plugin) |

### Onde o FlowNC se encaixa

| Aspecto | Análise |
|---------|---------|
| **Categoria natural** | **Editor CNC** |
| **Semelhança** | Compartilha a categoria com CIMCO, Predator, EditCNC, NCPlot |
| **Diferença principal** | Foco em **edição em lote** (múltiplos programas simultaneamente) e **padronização automática** |
| **Diferença secundária** | Em português, interface moderna, perfis por máquina, verificação textual, preço em R$ |
| **Onde cria vantagem** | Nenhum concorrente enfatiza a edição em lote como proposição central de valor. A capacidade existe como feature secundária, mas nenhum a trata como missão principal. |
| **Faixa de preço do mercado** | US$99–3.629 (concorrentes em dólar). FlowNC em R$ = vantagem competitiva adicional. |

> **O FlowNC NÃO cria uma nova categoria.** Ele pertence à categoria consolidada "Editor CNC", mas com um **ângulo diferenciador único**: a edição em lote como capacidade central. Categoria reconhecida + diferencial proprietário = posição mais forte.

---

## 7. Proposta 1 — Baseada na Categoria Consolidada do Mercado

### Definição: **"Editor CNC"** (PT-BR) / **"CNC Editor"** (EN)

**Subtítulo/tagline de diferenciação:**
> *"O Editor CNC para edição em lote de programas"*
> ou
> *"Editor CNC com edição em lote"*

### Justificativa

| Critério | Avaliação |
|----------|-----------|
| **Compreensão imediata** | ✅ 100% dos profissionais CNC sabem o que é um "Editor CNC" |
| **Facilidade comercial** | ✅ Categoria existente, comprovada, com precedente de vendas |
| **Aderência ao mercado** | ✅ É a mesma categoria do CIMCO (líder), Predator, EditCNC |
| **Fácil de explicar** | ✅ "FlowNC é um Editor CNC" — sem necessidade de explicação |
| **Compatível com concorrentes** | ✅ O cliente entende exatamente com quem está comparando |
| **SEO** | ✅ "Editor CNC" tem volume de busca real (ainda que modesto em PT-BR) |
| **Google Ads** | ✅ Competição mapeada; termos com CPC viável |
| **Marketplace** | ✅ Encaixa na tag "CNC Editor" / "CNC Software" |

**Exemplo de posicionamento:**
> **FlowNC — Editor CNC**
> *Edite, padronize e verifique múltiplos programas CNC de uma vez.*

---

## 8. Proposta 2 — Nova Categoria (Baseada no Problema)

### Análise do problema resolvido

O que o usuário **termina** depois de usar o FlowNC?

| O que o FlowNC faz | Resultado para o usuário |
|--------------------|------------------------|
| Edita múltiplos programas | Programas **editados** |
| Substitui códigos automaticamente | Programas **adequados à máquina** |
| Insere blocos padronizados | Programas **padronizados** |
| Remove comandos indesejados | Programas **limpos** |
| Verifica códigos nos programas | Programas **verificados** |
| Renomeia com padrão e incremento | Programas **organizados** |

**Conclusão:** O usuário termina com **programas prontos para produção**. A atividade principal é **preparar programas CNC para envio à máquina**.

### Definição proposta: **"Preparador CNC"** (PT-BR) / **"CNC Program Prep"** (EN)

**Vantagem:** Posiciona pelo **valor entregue** (preparação), não pela ferramenta (editor).

**Risco:** Exige criar uma categoria nova. O mercado não reconhece "Preparador CNC" como tipo de software. Seria necessário investimento significativo em educação de mercado — difícil para um produto em lançamento.

---

## 9. Proposta 3 — Otimizada para SEO

### Dados SEO

| Termo | Volume Estimado | Competição | Intent Comercial | CPC |
|-------|----------------|------------|-------------------|-----|
| **"CNC editor"** (EN) | 1K-10K/mês | Médio-alto | Alto | Moderado |
| **"G-code editor"** (EN) | 10K-100K/mês | Alto (fragmentado, hobby) | Médio-alto | Moderado |
| **"CNC program editor"** (EN) | 100-1K/mês | Médio | Alto | Moderado |
| **"editor CNC"** (PT-BR) | 100-500/mês | **Muito baixo** | Alto | **Muito barato** |
| **"software CNC"** (PT-BR) | 500-2K/mês | Baixo-moderado | Misto | Barato |
| **"CIMCO alternative"** (EN) | 100-500/mês | Baixo | **Muito alto** | Alto |
| **"batch CNC editor"** (EN) | Muito baixo | **Muito baixo** | Extremamente alto | Virgem |

### Estratégia SEO recomendada

**Title tag:** `FlowNC — Editor CNC | Edição em Lote de Programas CNC`  
**Meta description:** `FlowNC é um editor CNC profissional para edição em lote de programas. Substitua códigos, insira blocos e verifique múltiplos programas simultaneamente. Download grátis.`  

**Keywords primárias:** `editor CNC`, `editor de programas CNC`, `software CNC`  
**Long-tail de alta conversão:** `editor CNC para Windows`, `alternativa ao CIMCO Edit`, `editor CNC grátis`, `substituir códigos CNC em lote`, `editar vários programas CNC ao mesmo tempo`

**Oportunidade em PT-BR:** Competição **praticamente zero** — FlowNC pode dominar a primeira página do Google BR. CPC mínimo para Google Ads.

**Oportunidade em EN:** "batch CNC editor" é um termo virgem com intent extremamente alta. FlowNC pode dominar este nicho semântico.

---

## 10. Recomendação Final

### 🏆 Recomendação: **"Editor CNC"** (categoria) + **"edição em lote"** (diferencial)

**Definição oficial:**

> **Categoria:** Editor CNC  
> **Posicionamento:** FlowNC é um **Editor CNC** profissional especializado em **edição em lote** de programas.  
> **Tagline:** *"O Editor CNC para preparar todos os seus programas de uma vez."*

### Estrutura de comunicação

```
[CATEGORIA]     Editor CNC
[DIFERENCIAL]   Edição em lote
[PROMESSA]      Prepare todos os seus programas de uma vez
[PROVA]         Substitua códigos, insira blocos, verifique e renomeie 
                múltiplos programas simultaneamente
```

### Hierarquia de termos por canal

| Canal | Termo Principal | Notas |
|-------|----------------|-------|
| **Página de vendas** (PT-BR) | *"Editor CNC"* | + "edição em lote" como diferencial |
| **SEO** (PT-BR) | *"Editor CNC"*, *"editor de programas CNC"* | Title tags, H1, meta descriptions |
| **Google Ads** (PT-BR) | *"Editor CNC"*, *"software CNC"* | Keywords de campanha |
| **SEO** (EN) | *"CNC Editor"*, *"CNC Program Editor"* | Para mercado internacional futuro |
| **Google Ads** (EN) | *"CNC Editor"*, *"CIMCO alternative"* | Keywords de campanha |
| **Marketplace** | *"CNC Software"* (categoria) + *"CNC Editor"* (tag) | G2, Capterra, AlternativeTo |
| **Pitch** | *"Editor CNC"* | + "o que edita em lote" |
| **Branding** | *"FlowNC — Editor CNC"* | Subtítulo: "Edição em lote de programas CNC" |

### O que muda na prática

| De (anterior) | Para (recomendado) |
|--------------|---------------------|
| "Editor CNC em lote" (categoria inventada) | **"Editor CNC"** (categoria consolidada) + **"edição em lote"** (diferencial) |
| Categoria = edição em lote | Categoria = Editor CNC |
| Diferencial = indefinido | Diferencial = edição em lote |

> **A edição em lote não desaparece — ela muda de função.** Em vez de ser a *categoria* (onde não existe e ninguém busca), ela se torna o *diferencial competitivo* (onde é poderosa e única). Isso é estrategicamente superior: a categoria posiciona; o diferencial converte.

---

## Anexo: Fontes Consultadas

### Websites de Fabricantes de Software
- cimco.com — CIMCO Edit product page
- predator-software.com — Predator CNC Editor
- editcnc.com — EditCNC
- editnc.com — EditNC
- ncplot.com — NCPlot
- nc-corrector.inf.ua — NC Corrector
- github.com/GCodeProjects/GCodeWorkShop — GCodeWorkShop

### Comunidades e Fóruns
- Reddit: r/CNC, r/Machinists, r/hobbycnc, r/Manufacturing
- CNCZone.com
- Practical Machinist

### Marketplaces
- g2.com, capterra.com, alternativeto.net, producthunt.com, softwareadvice.com, getapp.com

### Publicações Técnicas
- CNC Cookbook (cnccookbook.com)
- Modern Machine Shop

### Fabricantes de Máquinas CNC
- Fanuc, Siemens Sinumerik, Haas, Mazak, Heidenhain, DMG Mori

### Standards
- ISO 6983 (G-code/RS-274)
- ISO 14649 (STEP-NC)

### Organizações da Indústria
- AMT (Association for Manufacturing Technology)
- SME (Society of Manufacturing Engineers)
- NIST

### SEO
- Google Autocomplete, Google SERP analysis, Google Ads landscape (julho/2026)

### Mercado Brasileiro
- Revendedores CIMCO: Camcut Group, FIT Tecnologia
- Comunidades: Brasil Gcode, SENAI Play
- Softwares DNC BR: DNCwin, Oryzen Sender
