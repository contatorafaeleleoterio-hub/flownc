# PLANO DE VIABILIDADE — Módulo Conversor CAD
**FlowNC · Módulo: Ferramentas › Conversor de Arquivos**
**Versão:** 1.0 · Status: Planejamento inicial (registro — não implementar agora)

> **Nota:** documento registrado para planejamento futuro. A análise de viabilidade do FlowNC está na seção **§10**, ao final. O plano original (§1–§9) foi mantido como recebido.

> **Objetivo desta sessão de planejamento:** registrar e deixar documentado o módulo Conversor CAD para implementação futura. Nada será decidido nem implementado agora. Decisões já fechadas pelo Mestre: o conversor resolve o problema por conta própria, sem depender do time de projeto (D2); e o v1 cobre apenas o necessário para resolver o caso citado — entrada `.x_t` → saída compatível com o Machining Strategist (`.igs`/`.stp`), sem STL/DXF/lote (D3). As demais decisões (D1, D4, D5, D6) ficam em aberto para quando o módulo for efetivamente planejado.

---

## 1. PROBLEMA REAL (contexto técnico)

| O que chega | Formato | Criado por |
|---|---|---|
| Arquivo do projeto | `.x_t` / `.x_b` | SolidWorks, NX, Solid Edge (kernel Parasolid — Siemens) |
| O que o Machining Strategist precisa | `.igs` / `.iges` ou `.stp` | Formato neutro CAD |

**O atrito atual:** Quando o arquivo chega com a extensão errada ou no formato nativo do projeto, o operador precisa voltar ao time de projetos para pedir reconversão — perda de tempo, dependência externa, fricção desnecessária.

**A solução:** Um módulo de conversão embutido no FlowNC que transforma o arquivo recebido no formato compatível com o Machining Strategist, sem sair do sistema.

---

## 2. DIAGNÓSTICO TÉCNICO — O QUE É VIÁVEL SEM CUSTO

### Por que conversão de CAD é difícil
Formatos CAD sólidos não são como converter PDF para Word. Cada formato armazena geometria matemática de forma diferente (B-Splines, NURBS, representação de fronteiras — B-Rep). Converter significa reconstruir a geometria em outra representação.

### Mapa de viabilidade técnica

| Conversão | Tecnologia | Viabilidade | Confiabilidade |
|---|---|---|---|
| **STEP → IGES** | pythonOCC (Open CASCADE) | ✅ Gratuito | Alta |
| **IGES → STEP** | pythonOCC | ✅ Gratuito | Alta |
| **STEP → STL** | pythonOCC | ✅ Gratuito | Alta |
| **IGES → STL** | pythonOCC | ✅ Gratuito | Alta |
| **BREP → STEP/IGES** | pythonOCC | ✅ Gratuito | Alta |
| **x_t → STEP / IGES** | FreeCAD headless | ⚠️ Gratuito, limitado | Média — funciona para geometrias simples a médias; falha em modelos muito complexos |
| **SAT/ACIS → STEP** | FreeCAD headless | ⚠️ Gratuito, limitado | Média |
| **STL → STEP** | Complexo (mesh → sólido) | ❌ Não recomendado | Baixa — requer reconstrução de superfície |
| **x_t completo** | Parasolid SDK (Siemens) | 💰 Licença paga | Altíssima |

> **Nota sobre o problema imediato:** Se o time de projeto puder enviar o arquivo como **STEP (`.stp`)** em vez de `.x_t`, a conversão para IGES fica 100% gratuita e confiável via pythonOCC — sem instalar nada extra. Vale levantar essa possibilidade antes de implementar.

---

## 3. FORMATOS PRIORITÁRIOS PARA O SETOR CNC/USINAGEM

### Tier 1 — Implementar no v1 (gratuito, confiável, cobre 80% dos casos)

```
STEP (.stp / .step)  ←→  IGES (.igs / .iges)
STEP (.stp / .step)   →  STL  (.stl)
IGES (.igs / .iges)   →  STL  (.stl)
```

### Tier 2 — Implementar no v2 (gratuito, confiabilidade média)

```
x_t  (.x_t / .x_b)   →  STEP (.stp)      via FreeCAD headless
x_t  (.x_t / .x_b)   →  IGES (.igs)      via FreeCAD headless
SAT  (.sat / .sab)    →  STEP (.stp)      via FreeCAD headless
DXF  (.dxf)           →  outros           via ezdxf (Python)
```

### Tier 3 — Futuro / avaliar custo-benefício

```
CATIA V5 (.CATPart)    →  STEP            via PythonOCC + módulo externo
SolidWorks (.SLDPRT)   →  STEP            requer SolidWorks instalado
Rhino (.3dm)           →  STEP            via rhino3dm (Python, gratuito)
DWG (.dwg)             →  DXF             via ezdxf ou ODA (pago)
```

---

## 4. ARQUITETURA DO MÓDULO

### Integração no FlowNC Desktop (Python + PySide6)

O conversor será uma nova aba na sidebar do FlowNC Desktop, sob **"Ferramentas › Conversor CAD"**.

```
FlowNC Desktop
│
├── [sidebar nav]
│   ├── Lote
│   ├── Editor
│   └── Ferramentas
│       ├── Calc. Massa
│       ├── Calc. Trig.   [futuro]
│       └── Conversor CAD  ← NOVO
│
└── [conversor_module/]
    ├── converter_core.py     ← lógica de conversão (sem UI)
    ├── converter_ui.py       ← widget PySide6
    ├── engines/
    │   ├── engine_occt.py    ← pythonOCC (Tier 1)
    │   └── engine_freecad.py ← FreeCAD headless (Tier 2)
    └── format_registry.py    ← mapa de formatos suportados
```

### UI do módulo Conversor (wireframe conceitual)

```
┌── Ferramentas › Conversor CAD ───────────────────────────────────┐
│                                                                    │
│  ARQUIVO DE ENTRADA                                                │
│  ┌──────────────────────────────────────────┐  [📂 Abrir]        │
│  │  Arraste o arquivo aqui ou clique         │                    │
│  │  Formatos aceitos: x_t · stp · igs · sat │                    │
│  └──────────────────────────────────────────┘                    │
│  Detectado: PEÇA_SUPORTE.x_t  [Parasolid] · 1.2 MB              │
│                                                                    │
│  FORMATO DE SAÍDA                                                  │
│  ┌─────────────────────────────────────────┐                     │
│  │  IGES (.igs) — compatível com Machining  ▼                    │
│  └─────────────────────────────────────────┘                     │
│                                                                    │
│  DESTINO                                                           │
│  ┌──────────────────────────────┐  [📁 Escolher pasta]           │
│  │  Mesma pasta do arquivo      │                                 │
│  └──────────────────────────────┘                                 │
│                                                                    │
│  [▶  Converter]                                                    │
│                                                                    │
│  ─────────────────────────────────────────────────────────────── │
│  LOG                                                               │
│  ✓  Arquivo carregado: PEÇA_SUPORTE.x_t                          │
│  ✓  Engine: FreeCAD headless v0.21                                │
│  ✓  Conversão concluída: PEÇA_SUPORTE.igs (1.8 MB)               │
│  ✓  Salvo em: C:\Programas\SUPORTE\                               │
└────────────────────────────────────────────────────────────────── ┘
```

---

## 5. DEPENDÊNCIAS TÉCNICAS

### Para implementar Tier 1 (STEP ↔ IGES ↔ STL)

```
pip install pythonocc-core      # kernel Open CASCADE — a biblioteca principal
```

Tamanho: ~150 MB instalado. Funciona no Windows 10/11 sem instalar mais nada.

### Para implementar Tier 2 (x_t, SAT)

Duas opções:

**Opção A — FreeCAD como aplicação (recomendada para início):**
- O FreeCAD deve estar instalado na máquina do operador (gratuito)
- O FlowNC aciona `FreeCADCmd.exe` via subprocess com um script Python mínimo
- Vantagem: zero manutenção de libs; desvantagem: depende de o FreeCAD estar instalado

**Opção B — FreeCAD como biblioteca Python:**
- Instalar o pacote `freecad` via conda
- Mais complexo de empacotar no EXE final
- Para v2, avaliar após Tier 1 estável

---

## 6. LIMITAÇÕES CONHECIDAS — SER HONESTO COM O OPERADOR

| Situação | Comportamento esperado |
|---|---|
| Arquivo x_t muito complexo (montagens grandes) | Conversão pode falhar — FreeCAD tem limites no kernel Parasolid livre |
| Geometria degenerada / mal formada | Erro com mensagem clara no log — não converte parcialmente |
| IGES antigo (padrão anterior a 5.3) | pythonOCC lê, mas pode haver entidades não suportadas |
| STL → sólido CAD | Não suportado — informar ao operador que é uma via sem volta |
| Arquivo corrompido | Detectar e exibir erro antes de tentar converter |

> **Princípio herdado do v4 do painel:** mensagem de erro = efeito real. Se a conversão falhar, o sistema diz claramente — não converte silenciosamente e entrega um arquivo inválido.

---

## 7. PLANO DE EXECUÇÃO — FASES

### Fase 1 — Tier 1 funcionando (prioridade máxima)
**Escopo:** STEP ↔ IGES + STEP/IGES → STL
**Dependência:** `pythonocc-core` apenas
**Esforço estimado:** 1 sessão Claude Code (módulo isolado + UI básica)
**Entrega:** Módulo funcional integrado ao FlowNC Desktop

### Fase 2 — Tier 2 (x_t e SAT)
**Escopo:** x_t → STEP/IGES via FreeCAD headless
**Dependência:** FreeCAD instalado na máquina do operador
**Esforço estimado:** 1 sessão + testes com arquivos reais
**Entrega:** Mesma UI com detecção automática de engine

### Fase 3 — Refinamento e detecção automática
**Escopo:**
- Detectar formato de entrada automaticamente (sem o operador precisar saber o tipo)
- Sugerir o formato de saída ideal com base no software de destino
- Histórico de conversões
- Conversão em lote (múltiplos arquivos)

---

## 8. FORMATO DE REGISTRO DE CONVERSÃO (histórico)

```json
{
  "timestamp": "2026-06-16T14:23:01",
  "input":  { "file": "PEÇA_SUPORTE.x_t", "format": "parasolid", "size_kb": 1240 },
  "output": { "file": "PEÇA_SUPORTE.igs", "format": "iges",      "size_kb": 1830 },
  "engine": "freecad_headless_0.21",
  "duration_s": 4.2,
  "status": "ok",
  "warnings": []
}
```

Isso alimenta futuramente a tela **Histórico** do FlowNC.

---

## 9. DECISÃO RECOMENDADA PARA INICIAR

1. **Implementar Fase 1 agora** (Tier 1 — STEP ↔ IGES) — cobertura imediata do caso mais confiável, zero custo de licença, produção em 1 sessão

2. **Orientar o time de projeto** a enviar `.stp` em vez de `.x_t` sempre que possível — elimina 70% do problema atual sem nenhum desenvolvimento

3. **Implementar Fase 2** após confirmar que os arquivos `.x_t` recebidos são convertíveis pelo FreeCAD (testar com 3 arquivos reais antes de desenvolver)

4. **Não tentar implementar STL → sólido** — é uma operação de reconstrução de geometria, não de conversão, e o resultado raramente é utilizável em CAM

---

## 10. ANÁLISE DE VIABILIDADE — CONTEXTO FLOWNC (acréscimo Claude Code)

> Esta seção avalia o plano contra a **realidade do FlowNC hoje** (PySide6 + PyInstaller, EXE portátil, v4 único alvo). É a parte que importa antes de planejar de verdade.

### 10.1 Veredito geral
Plano **tecnicamente correto e bem dividido em tiers**. O diagnóstico de dificuldade do CAD está certo, a priorização (STEP↔IGES primeiro) é a decisão certa, e a honestidade sobre limitações (x_t, STL→sólido) está alinhada ao princípio "erro = efeito real" do v4. **Viável — com uma ressalva séria de empacotamento (§10.3).**

### 10.2 O ponto forte que muda tudo (atalho de negócio)
A recomendação §9.2 — **pedir `.stp` ao time de projeto** — é a de maior retorno e custo zero de código. Se o time exporta STEP na origem, o problema central (`.x_t` indesejado) desaparece sem desenvolver nada. **Antes de qualquer linha de código, validar isso.** Pode reduzir o módulo inteiro a "conveniência", não "necessidade".

### 10.3 Risco principal — EMPACOTAMENTO no EXE (não citado no plano)

> **Atualização (decisão do Mestre):** o EXE portátil via PyInstaller é **provisório** — escolhido só porque a empresa de teste não permite instalar nada. Quando o produto estiver validado, haverá **migração para a tecnologia de distribuição adequada** (instalador com ambiente embarcado). Portanto o risco abaixo **deixa de ser bloqueio** e vira "escolher o alvo de distribuição definitivo". Mantido aqui como contexto técnico.

O FlowNC entrega hoje um **EXE portátil via PyInstaller**. Isso colide com as duas engines:

- **pythonocc-core (Tier 1):** não instala via `pip` puro de forma confiável — é distribuído principalmente via **conda**, traz binários nativos do Open CASCADE (~150 MB+) e tem histórico de dor com PyInstaller (DLLs, plugins OCCT, `hiddenimports`). **Risco real:** inflar o EXE de portátil-leve para 200 MB+ e quebrar o build. Mitigação: validar `pyinstaller` + `pythonocc-core` num spike isolado **antes** de prometer "1 sessão".
- **FreeCAD headless (Tier 2):** o plano já assume FreeCAD instalado na máquina via subprocess — **decisão certa**, não tentar empacotar. Mas cria dependência externa: detectar `FreeCADCmd.exe` no PATH e degradar com mensagem clara se ausente.

**Conclusão (revista):** como a distribuição vai migrar para um instalador com ambiente embarcado (conda/venv empacotado), a `pythonocc-core` passa a ser **viável sem a dor do PyInstaller** — instala-se o ambiente completo no destino. O esforço da Fase 1 volta a ser realista em ~1 sessão de lógica/UI. **A decisão pendente não é mais "como empacotar", e sim "qual será o instalador definitivo"** (ver §10.7, decisão D1).

### 10.4 Ajustes de arquitetura para casar com o v4
- A pasta proposta `conversor_module/` foge do padrão do projeto (`flownc/ui/screens/` + `flownc/core/`). Encaixar como: **`flownc/core/conversor/`** (lógica + engines, testável sem UI) e **`flownc/ui/screens/conversor_screen.py`** (widget no QStackedWidget). Mantém o motor desacoplado da UI — igual ao que já se faz com `inplace_save.py`.
- O wireframe mostra "sidebar › Ferramentas" com submenu. O v4 atual usa **rail de 4 telas** (virando 5ª "Verificar" no redesign do Lote). Um submenu "Ferramentas" é **padrão novo de navegação** — decisão de UX que precisa nascer **primeiro no mockup** (`mockups/FlowNC_painel_final_aprovado.html`), conforme a regra MOCKUP PRIMEIRO. Não pular essa etapa.
- O histórico JSON (§8) deve reusar a infra da tela **Histórico** já existente, não criar um log paralelo.

### 10.5 Pontos de atenção menores
- **STL → CAM:** STL serve para impressão/visualização, raramente para usinagem CAM real (que quer B-Rep). Confirmar com o Mestre se STL é mesmo um alvo de saída útil ou só "porque dá".
- **Acentos em path/nome** (`PEÇA_SUPORTE`): tanto OCCT quanto FreeCAD via subprocess têm casos de borda com caracteres não-ASCII no Windows. Testar explicitamente — é comum no chão de fábrica BR.
- **Validação pós-conversão:** "status ok" não garante geometria válida. Ideal: reabrir o arquivo gerado e checar contagem de sólidos/faces > 0 antes de declarar sucesso.

### 10.6 Recomendação de sequência (ajustada)
1. **Validar o atalho de negócio** (pedir `.stp`) — pode encerrar o assunto.
2. **Spike de empacotamento** pythonocc-core + PyInstaller (1–2h) — gate técnico. Se quebrar o EXE portátil, repensar (ex.: módulo opcional baixável, ou conversor como processo externo).
3. **Mockup primeiro** da navegação "Ferramentas" + tela do conversor.
4. Só então **Fase 1** (Tier 1), depois Fase 2 com FreeCAD detectado em runtime.

**Esforço realista total até Fase 1 utilizável:** ~2–3 sessões, não 1 — por causa de empacotamento + mockup, não da lógica de conversão em si.

### 10.7 Decisões em aberto (para o planejamento futuro)

| # | Decisão | Recomendação | Status |
|---|---|---|---|
| **D1** | Tecnologia de distribuição definitiva (substitui o EXE portátil) | Instalador com ambiente conda/venv embarcado (ex.: Inno Setup + miniforge, ou `constructor`). Resolve nativos do OCCT sem dor. | Em aberto |
| **D2** | Depender do time de projeto exportar `.stp` na origem? | **DECIDIDO (Mestre): não depender.** O FlowNC vai para produção/comercialização e o conversor deve resolver sozinho — nem que se crie um motor de conversão à parte. O atalho de negócio fica como bônus, não como requisito. | ✅ Fechado |
| **D3** | STL é alvo de saída real? | **DECIDIDO (Mestre): não.** STL fora do escopo. v1 = só o necessário para resolver o problema citado: entrada `.x_t` → saída compatível com o Machining Strategist (`.igs`/`.stp`). Nada de STL, DXF, lote, etc. no v1. | ✅ Fechado |
| **D4** | Tier 2 (x_t via FreeCAD) entra no escopo, mesmo com confiabilidade média? | Sim, mas só depois de testar 3 arquivos `.x_t` reais. Se a maioria falhar, repensar. | Em aberto |
| **D5** | Limite do x_t complexo justifica orçar o Parasolid SDK (pago) algum dia? | Não no v1/v2. Reavaliar só se o FreeCAD falhar em volume relevante de peças reais. | Em aberto |
| **D6** | Onde o conversor entra na navegação? | Submenu "Ferramentas" é padrão novo → nasce primeiro no mockup. | Em aberto |

---

*Plano v1.0 + análise de viabilidade FlowNC — registrado para planejamento futuro. Não implementar sem GATE do Mestre.*
