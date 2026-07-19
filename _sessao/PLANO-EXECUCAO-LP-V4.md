# Plano de Execucao - LP v4 FlowNC

Data: 2026-07-17  
Status: pronto para execucao  
Frente: Estagio 3 do protocolo da pagina de vendas, com Gate 2 ja aprovado

## 1. Leitura obrigatoria antes de executar

Antes de editar qualquer arquivo, o agente deve ler estes arquivos, nesta ordem:

1. `docs/_canonico/02-CONTEXTO-FLOWNC.md`
2. `HANDOFF.md`
3. `docs/operacional/protocolo_pagina_vendas_flownc/PROTOCOLO.md`
4. `docs/marketing/01-COPY-PAGINA.md`, Parte E
5. `docs/marketing/02-DS-PAGINA.md`, seções 8 e 8.1
6. `docs/marketing/03-SPEC-IMAGENS.md`, seção 5
7. `docs/site/LP_v4/LP_v4_copy-secoes.md`
8. `docs/site/LP_v4/LP_v4_roteiro-video.md`
9. `docs/operacional/PROTOCOLO-DE-DEPLOY-SITE.md`, apenas se for publicar

Fonte de verdade da copy: Parte E de `docs/marketing/01-COPY-PAGINA.md`.  
Fonte de verdade visual: `docs/marketing/02-DS-PAGINA.md`, seção 8.  
Fonte de verdade dos ativos: `docs/marketing/03-SPEC-IMAGENS.md`, seção 5.

## 2. Objetivo

Criar a LP v4 do FlowNC como nova pagina de venda responsiva, substituindo a Parte D atual em `docs/site/index.html` somente depois de validada. A pagina deve converter para cadastro de e-mail/download beta, usando a copy aprovada, visual industrial sobrio, video demo como prova principal e formulario conectado ao endpoint existente `/api/lead`.

Leitura de design: landing page de aquisicao beta para fresador/operador CNC, com linguagem industrial tecnica, direta e confiavel. Variancia 5, movimento 4, densidade 4.

## 3. Regras vinculantes

- Nao reabrir copy, estrategia ou ordem das secoes: 10 secoes ja estao aprovadas.
- Categoria sempre "Editor CNC"; "edicao em lote" e diferencial, nunca categoria.
- Usar "salvar", nunca "gravar", exceto quando texto antigo estiver apenas em arquivo arquivado.
- Backup nao entra como argumento de venda.
- Pagina 100% anonima: nao mencionar fundador, foto, historia pessoal ou depoimento inventado.
- Sem prova social falsa, numero inventado, logo inventado ou estatistica nova.
- A unica tela do app na LP v4 e o video demo. O unico print permitido e o SmartScreen real na secao de instalacao.
- Mobile e desktop usam o mesmo `index.html`; `mobile.html` permanece apenas como redirect.
- Todos os CTAs de baixar rolam para a Secao 9, formulario de e-mail.
- Trabalho inicial deve nascer em area de refino, nao direto em producao.

## 4. Estrutura de arquivos alvo

Criar uma area de refino se ela ainda nao existir:

- `docs/site/_refino/lp-v4/index.html`
- `docs/site/_refino/lp-v4/assets/css/lp-v4.css`
- `docs/site/_refino/lp-v4/assets/js/lp-v4.js`
- `docs/site/_refino/lp-v4/assets/media/` para video, teaser, posters e SmartScreen quando produzidos

Reutilizar da producao:

- `docs/site/assets/img/fundo-hero-industrial@1x.webp`
- `docs/site/assets/img/fundo-hero-industrial@2x.webp`
- `docs/site/assets/img/bg-transicao-spindle@1x.webp`
- `docs/site/assets/img/bg-transicao-spindle@2x.webp`
- `docs/site/assets/img/logo_flownc.png`
- `docs/site/functions/api/lead.js`
- `docs/site/termos.html`
- `docs/site/privacidade.html`

Promocao final:

- Quando aprovada, copiar/promover o HTML final para `docs/site/index.html`.
- Manter `docs/site/mobile.html` como redirect.
- Nao mover `docs/site/functions/`, `docs/site/assets/`, `docs/site/wrangler.toml` nem arquivos legais.

## 5. Ordem de execucao

### Etapa 0 - Preparar seguranca da frente

1. Rodar `git status --short` e registrar alteracoes existentes.
2. Confirmar que `docs/site/index.html` atual e a Parte D.
3. Confirmar que `docs/site/mobile.html` e redirect para `/`.
4. Criar a pasta de refino `docs/site/_refino/lp-v4/`.
5. Copiar a estrutura minima da pagina atual apenas como referencia tecnica, nao como copy final.

Criterio de pronto: a area de refino existe e a producao permanece intacta.

### Etapa 1 - Criar HTML base da LP v4

Montar `docs/site/_refino/lp-v4/index.html` com:

1. `<html lang="pt-BR">`, meta viewport, title e meta description da Parte E.
2. Header com logo, links: Demo, Como funciona, Instalacao, FAQ, Baixar gratis.
3. 10 secoes na ordem aprovada: Topo, Demonstracao, Problema, Como funciona, O que ele faz, Como instalar, Aviso do beta, FAQ, Chamada final + e-mail, Rodape.
4. Anchors estaveis: `#topo`, `#demo`, `#problema`, `#como-funciona`, `#recursos`, `#instalacao`, `#beta`, `#faq`, `#baixar`.
5. Todos os CTAs de download apontando para `#baixar`.
6. `body data-versao="LP_V4"` para o POST de lead.

Criterio de pronto: abrir o HTML no navegador mostra as 10 secoes na ordem certa, mesmo sem CSS final.

### Etapa 2 - Implementar CSS visual

Criar `assets/css/lp-v4.css` com tokens do DS:

1. Cores, fontes, espacamentos, raios e sombras de `02-DS-PAGINA.md`.
2. Tema unico: hero e fechamento escuros; miolo claro.
3. Hero com foto industrial de fundo e overlay, sem card envolvendo o texto principal.
4. Secao 9 com foto `bg-transicao-spindle` e overlay.
5. Cards discretos, raio maximo 12px, sem cards dentro de cards.
6. Tipografia mobile-first, sem escala por viewport que quebre palavras.
7. `@media (prefers-reduced-motion: reduce)` desligando animacoes.
8. Estados de foco visiveis em links, botoes, accordion e formulario.

Criterio de pronto: layout responsivo sem sobreposicao em 360px, 768px, 1366px e 1920px.

### Etapa 3 - Implementar componentes

Componentes obrigatorios:

1. Botao CTA primario laranja: "Baixar o FlowNC gratis" no desktop; no hero mobile, "Me manda o link pra baixar no PC".
2. Botao fixo inteligente "Baixar gratis", visivel depois do hero e escondido quando `#baixar` estiver visivel.
3. Player do teaser no hero: autoplay muted loop playsinline preload metadata, com poster.
4. Player principal da Secao 2: controls playsinline preload none, com poster.
5. Legendas da demo: 1 Aponte a pasta, 2 Monte a alteracao, 3 Confira e salve.
6. Cards da Secao 4 com micro-animacao G54 para G55 no passo 2.
7. Lista de 5 recursos na Secao 5 com icones SVG inline.
8. Bloco SmartScreen na Secao 6 com imagem real quando existir.
9. FAQ em accordion acessivel.
10. Formulario de email com honeypot, loading, sucesso e erro.

Criterio de pronto: todos os componentes existem e funcionam sem biblioteca externa.

### Etapa 4 - Integrar formulario e e-mail de boas-vindas

Reutilizar o endpoint `/api/lead`, mas alinhar a LP v4:

1. O formulario envia `{ email, origem, versao, site_url }`.
2. `origem` deve ser `mobile` quando viewport indicar celular, senao `desktop`.
3. `versao` deve ser `LP_V4` ou um valor de ate 8 caracteres compativel com o limite atual do backend. Se mantiver o limite de 8, usar `LPV4`.
4. Honeypot deve usar o campo `site_url`, porque o backend descarta esse campo.
5. Mensagens visiveis seguem a Parte E:
   - sucesso: "Pronto! O link ta no seu e-mail. Se nao chegar em 1 minuto, olhe o spam."
   - email invalido: "Confere o e-mail - parece incompleto."
   - falha: "Nao foi dessa vez - tente de novo ou escreva pra contato.flownc@gmail.com"
6. Atualizar `docs/site/functions/api/lead.js` quando a LP v4 for promovida, trocando assunto e corpo do e-mail pelo texto aprovado em `01-COPY-PAGINA.md` E.12.
7. Preservar fallback atual: erro interno do D1/Resend nao pode travar a conversao.

Criterio de pronto: POST local/remoto retorna 200 para email valido e 400 para email invalido; honeypot preenchido retorna 200 sem gravar.

### Etapa 5 - Produzir ou encaixar ativos pendentes

Ativos obrigatorios para entrega final:

1. `VIDEO-01` principal, 41s, 30 programas, roteiro aprovado em `LP_v4_roteiro-video.md`.
2. Teaser de 10s cortado do mesmo video.
3. Posters WebP do video principal e do teaser.
4. `SMART-02`, print real do SmartScreen com destaque em "Mais informacoes" e "Executar assim mesmo".

Fallback permitido para refino, nao para producao final:

1. Usar `docs/site/assets/img/hero-demo-loop.mp4` e `.webm` como placeholder do teaser.
2. Usar um bloco visual reservado para o player principal com poster temporario.
3. Usar mockup HTML/CSS do SmartScreen apenas como placeholder identificado no codigo.

Criterio de pronto final: nenhum placeholder visual pendente antes de publicar.

### Etapa 6 - Implementar animacoes aprovadas sem pesar a pagina

Como `LP_v4_animacoes.md` ainda esta em proposta, aplicar por padrao apenas as animacoes ja previstas no contrato:

1. Reveal leve ao rolar com IntersectionObserver.
2. Micro-animacao G54 para G55 na Secao 4.
3. Botao fixo inteligente.
4. Microinteracoes do formulario.
5. Legendas sincronizadas com video somente depois que `VIDEO-01` existir; antes disso, manter estaticas.

Nao implementar animacoes 1, 2, 4, 7, 8, 10 ou 12 como obrigatorias sem aprovacao explicita por numero.

Criterio de pronto: `prefers-reduced-motion` desliga tudo e o JS continua abaixo de 10 KB minificado ou proximo disso.

### Etapa 7 - Otimizar performance

1. CSS proprio, sem framework e sem biblioteca externa.
2. JS vanilla com `defer`.
3. Fontes IBM Plex locais em WOFF2; no maximo 2 familias e 4 pesos.
4. Hero background como LCP, nao lazy; usar `image-set()` ou media query para @1x/@2x.
5. Imagens abaixo da dobra com `loading="lazy"` e `decoding="async"`.
6. Todo `<img>` com `width` e `height`.
7. Video principal com `preload="none"`.
8. Teaser com `preload="metadata"`, 720p, ate 1,5 MB.
9. Orçamento: carga inicial ate 1,5 MB; Lighthouse mobile >= 90; CLS < 0,1; LCP < 2,5s como meta.

Criterio de pronto: Lighthouse local/mobile sem alerta grave de LCP/CLS e sem download inicial do video principal.

### Etapa 8 - QA funcional e visual em refino

Rodar:

1. Abrir `docs/site/_refino/lp-v4/index.html` no navegador.
2. Testar ancoras do header e todos os CTAs.
3. Testar accordion via mouse e teclado.
4. Testar formulario com email invalido, valido e honeypot.
5. Testar layout em 360x740, 390x844, 768x1024, 1366x768 e 1920x1080.
6. Verificar que nao ha texto cortado, botao quebrado em duas linhas ou bloco sobreposto.
7. Verificar que nenhuma secao usa print do app fora do video e do SmartScreen.
8. Procurar termos proibidos:
   - "editor em lote"
   - "editor de G-code em lote"
   - "Editor CNC em lote"
   - "gravar" em copy visivel nova
   - "backup" como argumento de venda
   - nome/foto/historia do fundador

Criterio de pronto: QA visual e textual sem falhas bloqueantes.

### Etapa 9 - Promover para producao local

Depois da aprovacao do Mestre sobre a area de refino:

1. Arquivar a Parte D atual, se ainda nao estiver preservada em `_paginas-arquivadas/` ou `_versoes/`.
2. Promover o HTML da LP v4 para `docs/site/index.html`.
3. Ajustar caminhos de CSS/JS/midia para funcionarem a partir da raiz `docs/site/`.
4. Se CSS/JS ficarem na raiz, usar nomes explicitos: `lp-v4.css` e `js/lp-v4.js`.
5. Manter `docs/site/mobile.html` como redirect.
6. Atualizar `docs/site/functions/api/lead.js` com assunto/corpo de boas-vindas aprovado.
7. Remover marca de proposta da Parte E dos contratos somente se esse for o procedimento aprovado da sessao; caso contrario, registrar pendencia.

Criterio de pronto: abrir `docs/site/index.html` localmente mostra a LP v4 final.

### Etapa 10 - QA de producao local

Rodar antes de deploy:

1. `rg -n "editor em lote|editor de G-code em lote|Editor CNC em lote|backup|gravar" docs/site/index.html docs/site/js docs/site/functions/api/lead.js`
2. Validar HTML em navegador.
3. Rodar um servidor local se necessario para testar `fetch`, videos e paths relativos.
4. Testar POST para `/api/lead` em ambiente Pages local ou direto no endpoint remoto apos deploy.
5. Conferir que `mobile.html` redireciona preservando query/hash.

Criterio de pronto: nenhum termo proibido em copy visivel nova e nenhum link quebrado relevante.

### Etapa 11 - Deploy, se autorizado

Deploy so quando o Mestre pedir para publicar:

```powershell
cd docs/site
npx wrangler pages deploy . --project-name flownc-site --branch master --commit-dirty=true
```

Na saida, confirmar:

- "Compiled Worker successfully"
- "Uploading Functions bundle"

Depois verificar:

```powershell
curl -s -o /dev/null -w "POST %{http_code}`n" -X POST https://flownc-site.pages.dev/api/lead -H "Content-Type: application/json" -d "{\"email\":\"teste@exemplo.com\"}"
curl -s https://flownc-site.pages.dev | Select-String -Pattern "<h1"
```

Esperado: POST 200 e H1 "Corrija 30 programas de uma vez".

Criterio de pronto: site no ar com LP v4 e formulario funcionando.

### Etapa 12 - Fechamento da sessao

1. Atualizar `_sessao/entrega.html` editando apenas o JSON.
2. Atualizar `HANDOFF.md` em ate 20 linhas.
3. Atualizar `docs/_canonico/02-CONTEXTO-FLOWNC.md` se houver decisao duradoura nova.
4. Registrar licao em `LESSONS.md` se houver erro/correcao relevante.
5. Se a entrega foi aprovada e promovida, registrar changelog nos contratos de marketing.
6. Commitar sem push, salvo pedido contrario.

## 6. Checklist final de aceite

- [ ] A LP v4 tem as 10 secoes aprovadas e nenhuma secao extra.
- [ ] Copy bate com `01-COPY-PAGINA.md` Parte E.
- [ ] Visual bate com `02-DS-PAGINA.md` seção 8.
- [ ] Ativos batem com `03-SPEC-IMAGENS.md` seção 5.
- [ ] Video principal nao carrega no page load.
- [ ] Teaser e hero nao quebram LCP.
- [ ] Formulario envia lead e nao trava download por erro interno.
- [ ] E-mail de boas-vindas usa assunto/corpo da LP v4.
- [ ] Mobile usa o mesmo `index.html`.
- [ ] `mobile.html` segue redirect.
- [ ] Sem prova inventada.
- [ ] Sem founder/anônimo quebrado.
- [ ] Sem backup como argumento.
- [ ] Sem "gravar" na copy nova visivel.
- [ ] Sem chamar FlowNC de "Editor CNC em lote".
- [ ] Lighthouse mobile >= 90 ou divergencia justificada.

## 7. Pendencias conhecidas

1. `VIDEO-01` ainda precisa ser produzido.
2. `SMART-02` ainda precisa ser capturado no Windows real.
3. As 12 animacoes em `LP_v4_animacoes.md` ainda aguardam aprovacao por numero; so implementar as que ja estao previstas nos contratos ou forem aprovadas pelo Mestre.
4. A promocao para producao e deploy dependem de aprovacao explicita.

