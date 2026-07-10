# Contexto da sessão — 2026-07-10 · Página Storytelling + Pipelines autônomos

Resumo enxuto do que ficou decidido e aprendido nesta conversa. Serve de memória para a próxima sessão.

---

## 1. O que esta sessão produziu (artefatos + caminhos)

**Página de vendas (Versão 4 Storytelling):**
- `site/v3/index.html` — página única composta no arco D1→D7 com a copy ⭐ aprovada (Cenário 1). Reusa a camada CSS/JS que já existia. **Imagens ainda em placeholder.**
- `docs/.../REFATORACAO-PAGINA-VENDAS/14-COPY-DOIS-CENARIOS.md` — Cenário 1 **APROVADO**; Cenário 2 **pausado** (5 pendências do Mestre).
- `12-COMPONENTES.md` e `13-PLANO-IMPLEMENTACAO.md` — realinhados de A/B/C para **página única**.
- `16-CENAS-IMAGENS.md` — descrição das 4 cenas de atmosfera (o "o quê/porquê" de cada imagem).
- `17-PROTOCOLO-GERACAO-IMAGENS.md` — geração passo a passo com validação humana (versão manual).
- `15-IMAGENS-...md` — **superado** (reaproveitava contexto antigo); aponta para 16+17.
- `AUDITORIA-BRIEFING.md` — briefing para um agente auditor independente revisar meu trabalho.

**Pipelines autônomos (o padrão que o Mestre quer usar sempre):**
- `18-PIPELINE-IMAGENS-AUTONOMO.md` — Antigravity + Nano Banana Pro gera as 4 imagens sozinho, se autoavalia e regenera.
- `19-PIPELINE-AUTOMELHORIA.md` — loop de melhoria do **site**; preview + aprovação. Ledger: `site/v3/MELHORIAS-LEDGER.md`.
- `docs/operacional/PROTOCOLO-REFINO-DIARIO-SISTEMA.md` — loop diário de refino do **app**; atualiza docs ao fim. Ledger: `docs/operacional/MELHORIAS-SISTEMA-LEDGER.md`.
- Os dois ledgers já criados com linha "baseline".

---

## 2. Decisões firmadas

- **Página de aquisição = uma página Storytelling única** (arco D1→D7). O teste A/B/C fica **congelado**, não descartado.
- **Copy do Cenário 1 aprovada**; Cenário 2 (monetização/assinatura) pausado até o Mestre decidir 5 pendências (cancelamento, limite do grátis, portabilidade da licença, internet na assinatura, narrativa de origem).
- **Deploy dos loops = preview + aprovação manual.** Nada vai pra produção/master/EXE sozinho; fica em branch.
- **Ferramenta de imagem = Antigravity com Nano Banana Pro** (Gemini 3 Pro Image). Antigravity lê arquivos locais direto (basta o caminho + instrução, não colar conteúdo).

---

## 3. Aprendizados (incluindo meus erros assumidos)

- **Docs obsoletos causam erro.** Descrevi imagens erradas porque o `03-SPEC-IMAGENS.md` (da página **descartada**) nunca foi arquivado e coexistia com os docs do storytelling. **Regra:** arquivar o superado na hora; marcar como superado quando não der pra arquivar.
- **O hero do `index.html` está com placeholder de sistema (`SOL-01`)** — contradiz o storytelling (hero = usinagem). Já registrado no ledger como 1º candidato de correção.
- **Não houve validação visual real** (extensão do Chrome não conectou). Não mascarei — assumi.
- **Honestidade B2B:** IA só como atmosfera/fundo; telas do sistema = captura real; foto do fundador = real. Nunca inventar prova social, número ou recurso.
- **Verificar a ferramenta antes de prometer** (confirmei que o Antigravity gera imagem antes de montar o pipeline).

---

## 4. As heurísticas dos pipelines (o padrão reutilizável)

**Loop autônomo (todos os 3 pipelines usam a mesma espinha):**
`Auditar contra rubrica fixa → Escolher 1 (maior impacto ÷ menor risco) → Aplicar atômico → Verificar → Registrar no ledger → (preview/branch) → Relatar`. **Converge**: quando não há melhoria de alto valor, declara "convergiu" e para — não força mudança.

**3 trilhos anti-degradação (senão o loop piora o produto):**
1. **Rubrica fixa** = o alvo (Design System, contrato, acessibilidade, performance). Impede mudança "por gosto".
2. **Ledger persistente** = caderninho do que já foi feito. Impede repetir e desfazer → faz convergir.
3. **Verificação obrigatória** antes de subir. Impede degradar produção.

**Outras heurísticas:**
- **Uma melhoria por rodada, atômica** (~40 linhas de diff ou 1 componente). Grande demais → fatiar.
- **Autoavaliação por visão** (imagens): o agente **olha a própria imagem**, pontua um checklist e regenera até 3× antes de aceitar. Reduz retrabalho do Mestre.
- **Design System primeiro:** reusar peças existentes; peça nova nasce no DS `03/04`, depois vai ao contrato `01`, depois ao app. Nunca gambiarra direto no app.
- **Contratos canônicos protegidos:** consertar divergência pode ir direto (em branch); **mudar a intenção de design** vira **proposta** pro Mestre aprovar.
- **Atualizar os documentos ao fim de cada rodada** (HANDOFF, `02-CONTEXTO`, LESSONS/PLAN/MEMORY, ledger) — o próximo agente nunca parte de info velha.
- **Rodada headless** (sem tela): não atacar a rubrica "app↔contrato" sem screenshot; ficar no que dá pra ver por leitura de arquivo.
- **Auditoria adversarial:** entregar o trabalho a um agente cético independente, que prova com `arquivo:linha`, começa pelas suspeitas que o próprio autor assume, e **só aponta (não corrige)**.
- **Modelo por tarefa:** julgamento/auditoria/anti-regressão = Gemini 3 Pro ou Claude Thinking; Flash só pra mecânico (aceita coisa ruim).

---

## 5. Formato e tom (como o Mestre quer)

- **PT-BR, informal e direto.** Resposta curta, só o pedido, sem preâmbulo. Resumo de 2–3 linhas ao concluir.
- **Explicar termo técnico em linguagem simples**, com analogia curta (o Mestre não é técnico). *Os documentos podem ser técnicos (são pra ferramenta ler); a explicação ao Mestre é que tem que ser simples.*
- **Entregar arquivo com o caminho absoluto do Windows num bloco de código** (pro botão "Copiar").
- **Pausar ao fim de cada etapa** e esperar "pode seguir". Não emendar etapas sozinho.
- **Decisão técnica: decidir sozinho** e apresentar pronto. **Decisão de negócio/risco: perguntar** já com a recomendação.
- **Toda pergunta vem com uma opção recomendada, como um especialista.** Nunca oferecer escolhas cruas: sempre indicar qual eu escolheria (marcada "Recomendado", em primeiro) e o porquê curto. O Mestre decide, mas parte de uma recomendação de quem entende.
- **Assumir os próprios erros** — pro Mestre isso é vantagem, não problema.
- **Qualidade acima de economia de trabalho** — não cortar caminho.

---

## 6. Estado atual e próximos passos

- **Auditoria pendente:** o Mestre vai rodar o `AUDITORIA-BRIEFING.md` num agente independente (Gemini 3 Pro/Claude Thinking) e trazer os achados pra eu corrigir.
- **Imagens:** rodar o `18-PIPELINE-IMAGENS-AUTONOMO.md` no Antigravity gera as 4 cenas de atmosfera.
- **Depois das imagens + auditoria:** ligar as imagens no `index.html`, corrigir o hero, fazer o QA (S8) e então publicar da raiz `site/`.
- **Loops prontos pra estrear** — site (doc 19) e sistema (protocolo diário), cada um com seu ledger.

**Como disparar cada pipeline (no Antigravity, modelo Gemini 3 Pro):** cada documento tem, na última
seção, o **comando único** pronto pra colar — basta apontar o caminho do arquivo e mandar executar de
forma autônoma. Gatilho do refino do app: o Mestre digita **"refino diário"**. Antigravity lê o arquivo
direto (não precisa colar o conteúdo).
