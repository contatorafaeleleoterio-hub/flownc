# FlowNC — Treinamento do Agente (Documento 1 de 2 — Essencial)

> **Leia este arquivo primeiro.** Ele contém tudo que um agente precisa para trabalhar no FlowNC sem fazer perguntas desnecessárias. Complemento técnico: `02-FLOWNC-TECNICO.md`.

---

## 1. O que é o FlowNC

**FlowNC** é um **Editor CNC** desktop Windows especializado em **edição em lote de programas G-code**. A ação central é **substituir código** em múltiplos arquivos de uma vez; inserção de blocos, remoção de comandos e renomeação existem ao redor dela.

> **★ LEIA ANTES DE QUALQUER COISA (atualizado 04/08/2026).** Duas fontes canônicas mandam neste documento e o superam em caso de divergência:
> - **`docs/_canonico/14-ROTINA-REAL-DO-OPERADOR.md`** — como o trabalho realmente acontece.
> - **`docs/_canonico/13-PANORAMA-DA-DOR.md`** — onde dói e a hierarquia das 5 dores.
>
> **O erro mais caro que um agente comete neste projeto** é tratar o trabalho do operador como um fluxo linear de passos. **Não é.** São **seis caminhos disparados por evento** (`08-DECISOES.md` `#18`), e na maioria dos dias o caminho é "não há o que fazer".

| Campo | Valor |
|-------|-------|
| **Categoria oficial** | Editor CNC |
| **Diferencial** | Edição em lote (diferencial, **nunca** a categoria) |
| **Slogan** | "Edição de múltiplos programas, sem medo de errar." |
| **Versão** | v4.0 (hardcoded no HTML do contrato) |
| **Plataforma** | Windows desktop, offline, EXE portátil (onedir PyInstaller) |
| **Idioma** | Português do Brasil |

### Propósito (ordem de importância)
1. **Preparar a fila magazinada para rodar** — deixar programas prontos em sequência (T/H, origens, cabeçalhos) de uma vez, em vez de programa por programa. ⚠ **Não é o dia a dia**: o padrão é rodar com a ferramenta na posição 1 e trocar manualmente; a fila magazinada acontece **por designação**, e é a dor mais **cara**, não a mais **frequente**
2. **Ser o editor do setor** no dia a dia — familiar como o Bloco de Notas, porém feito para o chão de fábrica. ⚠ Útil em **30–40% do tempo**; o resto do trabalho já está padronizado
3. **Centralizar ferramentas** de apoio (visão futura — não implementar agora)

### Usuário
- **Quem usa:** operador CNC, preparador, programador — chão de fábrica, baixa afinidade com software
- **Quem compra (decisor):** dono de usinagem, gestor industrial, gerente de produção. **O critério dele é máquina não parada, em qualquer horário** — prefere ver o operador parado olhando a máquina rodar do que a máquina parada. Nunca "produção fora do turno"

---

## 2. Problema que o FlowNC resolve

Quando um dos caminhos de edição dispara, o operador recebe um lote de **6 a 10 programas** em ficha de processo e precisa editar cada um manualmente no Bloco de Notas (G54→G55, trocar T/H, inserir blocos de rotação, remover comandos variáveis como `S`). O lote **dobra para 12–20** quando a máquina usina duas peças (`G54` + `G55`).

**Números canônicos** (edição de ~10 programas): manual **5–10 min, ou mais** → FlowNC **2–4 min**. Fonte: `13-PANORAMA-DA-DOR.md` §2.2 e `14` §4.3–4.4. Não usar outros números.

### Os seis caminhos (o que dispara o trabalho)

| | Caminho | Disparado por | Alcance |
|---|---|---|---|
| **A** | Nada a fazer | Programa chega pronto | — |
| **B** | Correção pontual | Parâmetro esquecido pelo programador (**raro**) | 1 programa |
| **C** | Conferência dirigida | Operação exige que um código exista — ou não exista | 2, 4, 6+ |
| **D** | Realinhamento de ferramentas | Posições reais divergem do previsto | Vários |
| **E** | Mudança de máquina | A peça vai para outra máquina | Lote inteiro |
| **F** | Montar a fila magazinada | Designação explícita | Lote + painel |

### Três coisas que agente nenhum pode errar

1. **Não existe rotina de "abrir programa por programa só para conferir".** Foi negada pelo operador. A conferência é **dirigida**: ele já sabe qual código procura — o custo é **localizar** dentro de programa longo, repetido em vários arquivos.
2. **O Bloco de Notas não é vilão.** É costume, e ninguém se importa de usá-lo. O que falta é operação em lote e flexibilidade de formato. A familiaridade é **requisito** do produto: substitui-se o esforço, não o hábito.
3. **Substituir código é irrevogável e não deixa rastro.** É a ação mais usada do produto, e a ausência de registro do "antes" é a causa direta da revisão manual exaustiva. A fronteira do risco é a **gravação**, não a execução na máquina.

**Dores reais:**
- Abrir arquivo por arquivo e redigitar os mesmos códigos repetidamente
- Erro humano por fadiga visual → colisão de máquina, quebra de ferramenta
- Falta de padronização entre programas
- Dependência de pessoas específicas

---

## 3. Escopo atual (v4)

| Função | Status |
|--------|--------|
| Substituir código em lote (ex.: G54→G55, T1→T2) | ✅ |
| Inserir bloco em posição (início, fim, âncora) | ✅ |
| Renomear programa (nome do arquivo no disco) | ✅ |
| Remover código/token de linha | ✅ |
| Editor individual de G-code por arquivo | ✅ |
| Verificador em lote (presença/ausência de código) | ✅ |
| Biblioteca de snippets por máquina | ✅ |
| **Montagem de sequência** (gera o programa de chamada `M198 P____`) | ❌ **aprovada, não implementada** — `12-FUNCOES-DO-SISTEMA.md` #12 |
| Seletor de máquina (perfis isolados) | ✅ |
| Gravação atômica + dupla SHA-256 | ✅ |
| Histórico persistido | ✅ |
| Biblioteca de Consulta ISO Fanuc (read-only) | ✅ v4 (exceção aprovada) |
| Report de bugs offline-first | ✅ v4 (exceção aprovada) |
| Calculadoras / tabelas ISO / roscas / materiais | ❌ Futuro — só "em breve" no menu |

> **Regra sobre funções futuras:** aparecem no menu como itens *visíveis mas desabilitados/opacos*. Ao clicar: "disponível em breve". Sem tela, sem lógica.

---

## 4. Telas ativas (4 telas)

| Tela | Atalho |
|------|--------|
| Edições em Lote | Ctrl+1 (tela principal) |
| Editor 2D (G-code individual) | Ctrl+2 |
| Verificador em Lote | Ctrl+3 |
| Painel | Ctrl+0 |

---

## 5. Edições em Lote — a cadeia de um caminho, não o fluxo do produto

> ⚠ **Isto descreve os caminhos D, E e F.** Não é o fluxo do trabalho. Os caminhos **A** (nada a fazer), **B** (correção direta no Editor 2D) e **C** (só conferir e sair) **não passam por aqui** — e terminar sem publicar é **resultado legítimo**, nunca trabalho abandonado (`08-DECISOES.md` `#18`).

```
1. Escolher pasta / Importar programas
         ↓
2. Montar alterações (abas: Substituir | Inserir | Renomear | Remover)
         ↓
3. Edições aparecem como chips coloridos na linha de cada programa
         ↓
4. [Executar] → modal de confirmação → gravação atômica SHA-256 → relatório
```

No Caminho F o trabalho **ainda não acabou aqui**: falta montar a sequência de chamada, que hoje o operador digita à mão no painel da máquina, linha por linha (`14` §7).

### Tipos de alteração e chips
| Tipo | Cor do chip |
|------|-------------|
| Substituir | Laranja |
| Inserir | Verde |
| Renomear | Azul |
| Remover | Vermelho |
| Aviso / conflito | Âmbar |

### Estados de uma alteração (5 situações)

| Status | Significado | Bloqueia publicação? |
|--------|-------------|:--------------------:|
| `pendente` | montada, não executada ainda | Não |
| `aplicada` | executou com sucesso | — |
| `nao_encontrada` | código ausente no programa | Não |
| `conflito` | mesmo código, destinos divergentes no mesmo programa | **Sim** |
| `orfa` | alteração sem programa marcado | **Sim** |

---

## 6. Regras de produto inegociáveis

1. **Sem backup no app** — gravação atômica + SHA-256; a fonte de verdade é o PC do programador
2. **Números honestos** — contadores só após varredura real (conferência = publicação)
3. **Borda CNC no matcher** — `M8` ≠ `M80`, `T1` ≠ `T1.0` (match por palavra completa)
4. **Edições rodam em cadeia, na ordem do lote**
5. **Remover = substituir por vazio** (linha vazia resultante é apagada)
6. **Renomear = tudo-ou-nada** — validar colisões inteiras antes de mover qualquer arquivo
7. **Seleção não comanda alteração** — marcar/desmarcar nunca cria, apaga ou reordena alteração
8. **Nome do botão = efeito do botão** — "Executar" só executa; "Verificar" nunca grava
9. **Gravação = gesto deliberado** — "Executar" abre modal de confirmação antes de qualquer escrita

---

## 7. Design System — regras obrigatórias

### Identidade visual
| Elemento | Valor |
|----------|-------|
| **Azul marca** | `#2E6BE6` (estrutura, foco) |
| **Laranja ação** | `#E85D04` (claro) / `#F26511` (escuro) |
| **Texto sobre laranja** | `#21130A` (escuro, mín. 4.9:1 contraste) |
| **Tipografia interface** | IBM Plex Sans |
| **Tipografia códigos** | IBM Plex Mono |
| **Logomarca** | Usar sempre `docs/logo/logo_flownc.png` — **NUNCA recriar** |
| **Onde aparece a logo** | Só na gaveta lateral (`.sbnav`) |
| **Versão no cabeçalho** | `FlowNC®` + `v4.0` + `Trial` |

> **Fonte Inter e paleta HSL:** propostas de troca foram **descartadas** em 04/07/2026. IBM Plex e paleta atual são identidade. **Não repropor.**

### Botões (catálogo oficial — não inventar novas classes)
| Classe | Tamanho / Uso |
|--------|---------------|
| `.btn.cta` | 56px — "Executar" (CTA primário) |
| `.btn.cta.md` | 44px — CTAs laranja |
| `.btn.ghost` | Contorno / secundário |
| `.btn.ghost.xs` | Pequeno / terciário |
| `.btn.iconly` / `.btn.iconly.sm` | Apenas ícone |
| `.btn.segb` | Aba segmentada |
| `.btn-rowedit` / `.btn-rowdel` | Ações de linha |
| `.btn-act` / `.ed-save` | Ação de editor |

> ❌ **Classes proibidas** (antigas, removidas): `.btn-add`, `.btn-cta`, `.btn-exec`, `.btn-confirm`, `.btn-sm`, etc.

### Atalhos de teclado
| Atalho | Ação |
|--------|------|
| Ctrl+B | Abre/recolhe a gaveta lateral |
| Ctrl+1 / 2 / 3 / 0 | Navega entre telas |
| Espaço | Marca/desmarca programa focado |
| Ctrl+F | Foca a busca no painel G-code |
| Ctrl+S | Salva no painel G-code |
| Esc | Fecha painel/modal/dropdown |

---

## 8. O que NÃO fazer (proibições absolutas)

| Proibição | Motivo |
|-----------|--------|
| Alterar o **conteúdo** do programa ao renomear | Só o nome do arquivo muda |
| Criar backup no app | Decisão de produto — sem backup |
| Criar UI sem desenho prévio no mockup/DS | Processo MOCKUP-PRIMEIRO |
| Usar `_descarte/` como referência | Material obsoleto, descartado |
| Chamar o produto de "editor em lote" em copy ao cliente | Categoria oficial = "Editor CNC" |
| Recriar/redesenhar a logomarca por IA ou CSS | Usar sempre o ativo de `docs/logo/` |
| Usar `prompt()`/`alert()`/`confirm()` do browser | Quebram o DS — usar modal próprio |
| Propor troca para fonte Inter ou outra paleta | Decisão fechada em 04/07/2026 |
| Detalhar/implementar funções futuras da §4 | Só listar como "em breve" no menu |
| Consultar `docs/_canonico/` sem autorização para mudar | Contratos protegidos |

---

## 9. Mapa de documentação

| Assunto | Arquivo |
|---------|---------|
| Contexto completo do produto | `docs/_canonico/02-CONTEXTO-FLOWNC.md` |
| **Contrato visual (UI executável)** ★ | `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` |
| Tokens e componentes do DS | `docs/_canonico/03-DESIGN-SYSTEM.html` + `04-DESIGN-SYSTEM.md` |
| Mapa de elementos UI | `docs/_canonico/05-MAPA-ELEMENTOS.md` |
| PRD (o quê o produto faz) | `docs/_canonico/06-PRD.md` |
| Arquitetura técnica + ponte | `docs/_canonico/07-ARQUITETURA.md` |
| Decisões vinculantes | `docs/_canonico/08-DECISOES.md` |
| Interações e comportamentos | `docs/_canonico/09-GUIA-INTERACOES.md` |
| Plano ativo | `PLAN.md` (raiz) |
| Estado entre sessões | `HANDOFF.md` (raiz) |
| Como rodar / comandos | `CONTRIBUTING.md` (raiz) |
| Logo e proibições de uso | `docs/logo/README.md` |

---

## 10. Estado atual do projeto (2026-07-21)

- **App funcional e aprovado** — 4 telas, fluxo Conferir→Publicar real, 275 testes pytest verdes
- **LP v4 publicada em produção:** `https://flownc-site.pages.dev/` (commit `ed13756`)
- **Branch ativo:** `preview-melhorias`
- **UI real:** HTML carregado no QWebEngine via `web_shell.py`; UI Qt = fallback com `FLOWNC_WEB_UI=0`
- **Frente aberta:** correções da auditoria do painel — `docs/PLANEJAMENTO/AUDITORIA-CORRECOES-2026-07-06/02-BACKLOG-REFINADO.md`

---

## 11. Protocolo de início de sessão

1. Ler `HANDOFF.md` (estado atual no topo)
2. **Não varrer o projeto inteiro** — abrir só o necessário para a tarefa
3. Se tarefa visual → abrir `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` no browser
4. Se tarefa de código → abrir `docs/_canonico/07-ARQUITETURA.md`
5. Toda mudança visual nasce **primeiro no mockup**, depois vai ao app

---

## 12. Protocolo de entrega (`_sessao/entrega.html`)

Ao concluir qualquer tarefa: atualizar o arquivo `_sessao/entrega.html` editando **exclusivamente** o bloco `<script id="entrega-data" type="application/json">` (não recriar o HTML).

**Tipos de bloco disponíveis:**

| Tipo | Quando usar |
|------|-------------|
| `resumo` | O que foi feito |
| `decisoes` | Perguntas para o Mestre com opções clicáveis |
| `metricas` | Números / indicadores |
| `plano` | Progresso de execução |
| `codigo` | Trechos de código / diff |
| `arquivos` | Lista de arquivos criados/alterados |
| `comandos_qa` | Comandos de teste |
| `proximos_passos` | Handoff |

Ao final da resposta, fornecer o link:
```
file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/_sessao/entrega.html
```
