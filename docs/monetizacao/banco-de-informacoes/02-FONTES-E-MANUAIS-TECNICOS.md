# Catálogo 02: Fontes de Confiabilidade, Manuais CNC e Auditorias

> **Categoria:** Confiabilidade Técnica e Domínio CNC · **Status:** Quase-Canônico (Verificação de Engenharia)
> **Objetivo:** Garantir que o Linter (conferência G-code), as paletas visuais e a lógica de verificação do FlowNC obedeçam às normas reais das máquinas CNC.

---

## 1. `Manual_Programacao_Fanuc_CNC.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/PLANEJAMENTO/Manual_Programacao_Fanuc_CNC.md`
- **Tamanho:** 52 KB · **Tipo:** Manual Oficial Curado de Códigos e Ciclos Fanuc
- **Resumo e Conteúdo-Chave:**
  - Guia completo de programação para controladores Fanuc (a série mais utilizada no Brasil).
  - Tabela completa de códigos G (G00, G01, G02, G03, G40/G41/G42, G54-G59, G80-G89) e códigos M (M00, M01, M03, M06, M08, M30).
  - Regras de cancelamento obrigatório de compensação de raio (G40) e cancelamento de ciclos fixos de furação (G80) para evitar acidentes no fuso.
- **Quando o Agente deve usar:**
  - **Obrigatório:** Sempre que o agente for modificar, testar ou refatorar as regras do corretor/Linter (`flownc/core/` ou matcher de erros).
  - Para validar se um aviso de "código perigoso/ausente" emitido pelo painel de conferência está tecnicamente correto segundo o padrão Fanuc.

---

## 2. `ESTUDO-ANATOMIA-MAQUINAS.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/ESTUDO-ANATOMIA-MAQUINAS.md`
- **Tamanho:** ~18 KB · **Tipo:** Estudo Curado sobre Comportamento Físico de Centros e Tornos
- **Resumo e Conteúdo-Chave:**
  - Explica a mecânica física da máquina CNC (magazine de ferramentas, torre, fuso principal, avanços de avanço/corte, fixação de peças).
  - Disseca o custo e as consequências reais de colisões, quebra de insertos/fresas e perdas de zeramento (G54 vs. altura de ferramenta H).
- **Quando o Agente deve usar:**
  - Para entender o impacto prático ("no mundo real") dos erros de código detectados pelo FlowNC.
  - Para enriquecer a copy de benefícios emocionais e racionais ("evite quebrar o fuso ou a ferramenta de R$ 400 no turno da noite").

---

## 3. `AUDITORIA-360.md`
- **Caminho Absoluto:** `file:///c:/Users/USUARIO/Desktop/Projetos/Sistema_verificador_codigos_cnc/docs/marketing/AUDITORIA-360.md`
- **Tamanho:** ~22 KB · **Tipo:** Diagnóstico Geral da Solução vs. Concorrência
- **Resumo e Conteúdo-Chave:**
  - Avaliação holística de 360 graus sobre a usabilidade, propostas de valor, pontos fortes e lacunas do FlowNC em comparação ao ecossistema de software industrial brasileiro.
  - Alinha as frentes de produto, design e marketing na mesma direção de valor.
- **Quando o Agente deve usar:**
  - Para entender o direcionamento estratégico do produto em nível macro antes de iniciar grandes refatorações ou novas telas.
