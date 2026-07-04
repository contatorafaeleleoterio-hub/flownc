# Plano de Liberação do Beta — FlowNC (modelo teste)

> Criado: 2026-07-02 · Status: **aprovado em conceito pelo Mestre** — pendências marcadas com ⏳.
> Objetivo: colocar o FlowNC (.exe atual) nas mãos de testadores reais o quanto antes, com download pela página de vendas, sem risco de a versão de avaliação circular para sempre.
> Relação com outros docs: alimenta `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md` (botão de download do beta na página) e usa o `PROTOCOLO-DE-BUILD-EXE.md` na hora de gerar o pacote.

## Objetivo

O app está funcional em formato .exe (empacotamento PyInstaller). Antes da conversão futura para a "tecnologia ideal" (instalador assinado, controle de licença de verdade), queremos já:
1. Enviar para testadores selecionados e coletar feedback real de chão de fábrica.
2. Disponibilizar o download direto na página de vendas ("baixar e testar").
3. Garantir que a versão de teste **pare de funcionar sozinha** depois do período — ninguém fica com uma cópia eterna.
4. Transformar os testadores em prova social do lançamento (depoimentos, fotos, casos).

## Etapa 1 — Trava de tempo (expiração do beta)

- **Modelo:** data de expiração **fixa e embutida no build** (constante no código, ex.: `EXPIRA_EM`). Todo mundo que baixou o mesmo build expira no mesmo dia.
- **Período:** **~60 dias** a partir da data do build (margem folgada definida pelo Mestre). ⏳ Data exata definida no dia do build (build + 60).
- **Comportamento ao expirar:** tela amigável — "Sua versão de avaliação terminou. Baixe a versão mais recente em [página]" — e o app fecha. O link devolve o testador ao funil (nova rodada de beta ou compra, conforme a fase).
- **Aviso antecipado:** nos últimos 7 dias, faixa discreta no app: "Sua avaliação termina em X dias".
- **Proteção mínima contra voltar o relógio:** gravar a data da última execução; se a data atual do PC for anterior à última execução registrada, bloquear também. (Suficiente para beta — testador não é adversário; blindagem pesada fica para o licenciamento definitivo.)
- **Por que data fixa e não "60 dias após instalar":** não depende de gravar a instalação (apagável), todos expiram juntos, e cada rodada nova de teste força o download do build mais atual (com as correções).
- Status: ⏳ **a implementar** (pré-requisito do build beta).

## Etapa 2 — Informações no app

- Topbar já exibe **"v4.0 · Trial"** ✅.
- "Sobre": acrescentar número do build, **data de expiração** e canal de feedback ("achou um problema? fale com a gente"). ⏳ canal (e-mail/WhatsApp/formulário) a definir pelo Mestre.
- Mensagem de primeira execução: "Versão de avaliação para testadores — seus arquivos são editados localmente, nada sai do seu PC. Trabalhe sempre com backup da pasta." (transparência + proteção contra reclamação). ⏳ a implementar.

## Etapa 3 — Experiência de abertura do .exe ✅ IMPLEMENTADO (2026-07-02)

Problema identificado: o .exe demora vários segundos para abrir (característica do empacotamento Python), sem nenhum feedback — o usuário clicava de novo, abrindo várias janelas e podendo travar o sistema. Decidido e já implementado no código:

- **Splash imediato:** ao clicar no exe, aparece NA HORA uma janela com a logo FlowNC e o texto "Abrindo o FlowNC… Aguarde alguns segundos — não é preciso clicar de novo.", com barra laranja da marca. É exibida pelo próprio empacotador antes do programa carregar e fecha sozinha quando a janela principal abre. (Imagem: `flownc/assets/logo/splash.png`, gerada por `flownc/tools/gera_splash.py`; ligação no `FlowNC.spec`; fechamento em `main.py`.)
- **Trava de instância única:** se o usuário clicar de novo durante a abertura (ou tentar abrir uma segunda cópia), a cópia extra mostra "O FlowNC já está sendo aberto. Aguarde alguns segundos — a janela vai aparecer sozinha." e se encerra sem criar janela duplicada. (Mutex do Windows em `main.py`, liberado automaticamente pelo sistema mesmo em travamento.)
- **Vale a partir do próximo build** — o exe atual em `flownc/dist/` ainda não tem.

## Etapa 4 — Empacotamento e download

- **Formato:** ZIP da pasta `flownc/dist/FlowNC/` (local único oficial do build). O testador extrai e dá dois cliques no `FlowNC.exe` — sem instalador, sem pedir admin (resolve a objeção "TI não deixa instalar"). Instalador (Inno Setup) fica para o lançamento.
- **Nome do arquivo:** `FlowNC-Beta-<versão>.zip` (ex.: `FlowNC-Beta-4.0.1.zip`) — rastreia qual build cada testador tem.
- **SmartScreen:** o exe não é assinado; o Windows mostrará "editor desconhecido". Mitigação no beta: instrução ilustrada na página de download ("Mais informações → Executar assim mesmo"). Assinatura de código (~US$100–400/ano) fica para o lançamento pago.
- **Hospedagem:** ✅ DECIDIDO E IMPLEMENTADO (2026-07-03) — **GitHub Releases** (`FlowNC-Beta-4.0.1.zip`, 211MB; CDN gratuita, sem limite dos 25MB do Pages). R2/Drive descartados. Contagem de downloads: evento `download` no D1 (Sessão P6 do `PLANO-EXECUCAO-PAGINA-VENDAS.md`) + estatística nativa do GitHub.
- ✅ Decidido: download com **e-mail antes** (formulário → D1). Detalhe importante: no beta o e-mail é *portão suave* — o link do Releases é público e o formulário nunca bloqueia o download se a API falhar. Sem envio de e-mail transacional na v1 (o link aparece na tela).

## Etapa 5 — Fluxo completo do testador

```
Página de vendas → botão "Baixar o FlowNC Beta (grátis)"
  → (⏳ e-mail?) → download do ZIP → extrai → 2 cliques no FlowNC.exe
  → splash "Abrindo o FlowNC…" → usa por até ~60 dias
  → últimos 7 dias: aviso de expiração
  → expirou: tela com link de volta à página → nova versão ou compra
```

Em paralelo: coleta de depoimentos/fotos dos testadores (vira o bloco de prova social da página — ver `docs/marketing/04-PESQUISA-PAGINA-VENDAS.md`, PROVA-01/02).

## Checklist de execução (ordem)

1. [~] Decisões (2026-07-02/03): expiração = **01/09/2026** ✅ (03/07 + 60 dias; se o build atrasar, recalcular = data do build + 60) · e-mail antes do download = **SIM** (formulário → Cloudflare D1 gratuito, alimenta o painel administrativo — plano em `PLANO-PAINEL-ADMIN.md`) ✅ · canal de feedback = **Gmail** ✅ (`contato.flownc@gmail.com`) · CNPJ fora do escopo por ora ✅.
2. [x] Splash + trava de instância única (2026-07-02).
3. [ ] Implementar trava de expiração + aviso de 7 dias + tela de expirado.
4. [ ] Atualizar "Sobre" (build, expiração, feedback) + mensagem de primeira execução.
5. [ ] Rodar porteiro (`tools/verificar_projeto.py`) e build pelo `PROTOCOLO-DE-BUILD-EXE.md`.
6. [ ] Testar o ZIP num PC limpo (sem Python): splash, clique duplo repetido, SmartScreen, expiração (teste com data do PC adiantada).
7. [ ] Publicar o ZIP + página/botão de download com instrução do SmartScreen.
8. [ ] Enviar aos primeiros testadores e abrir o canal de feedback.
