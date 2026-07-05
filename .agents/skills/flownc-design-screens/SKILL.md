---
name: flownc-design-screens
description: Cria, redesenha e sincroniza novas telas, fluxos e componentes visuais do FlowNC. Use quando o pedido envolver nova funcao no painel, nova tela, alteracao de layout, padronizacao de cartoes/acoes, ajustes de design system, sincronizacao mockup-app, QWebEngine HTML UI, ou qualquer mudanca visual em docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html e flownc/.
---

# FlowNC Design Screens

## Regra Principal

Trabalhar como guardiao do contrato visual do FlowNC. Toda tela ou funcao visual nasce primeiro no mockup canonico, depois e sincronizada com o app real.

Fonte de verdade:

- Contexto do produto: `docs/_canonico/02-CONTEXTO-FLOWNC.md`
- Contrato visual: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`
- Tokens/componentes: `docs/_canonico/03-DESIGN-SYSTEM.html` e `docs/_canonico/04-DESIGN-SYSTEM.md`
- Mapa de elementos: `docs/_canonico/05-MAPA-ELEMENTOS.md`
- Fluxos/interacoes: `docs/_canonico/09-GUIA-INTERACOES.md`
- Arquitetura da ponte HTML-Python: `docs/_canonico/07-ARQUITETURA.md`

Nunca consultar nem reaproveitar material de `_descarte/` para decisoes de design.

## Fluxo Obrigatorio

1. Ler `docs/_canonico/02-CONTEXTO-FLOWNC.md` antes de qualquer decisao de produto.
2. Ler o trecho relevante de `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`; se a mudanca for visual ampla, ler tambem os tokens/componentes do design system.
3. Identificar qual padrao existente sera reutilizado: rail, cartao, tabela, badge, toolbar, gaveta, popover, toast, estado vazio, erro, sucesso, carregamento ou acao critica.
4. Desenhar a solucao primeiro no contrato visual HTML.
5. So depois sincronizar o app em `flownc/`, quando houver logica ou ponte Python envolvida.
6. Validar que mockup e app nao divergiram em layout, texto, estado, comportamento, tokens ou interacao.

## Diretrizes de Tela

- Reutilizar padroes existentes antes de criar componente novo.
- Manter o par visual da marca: azul como estrutura, laranja como acao.
- Usar linguagem de chao de fabrica em portugues do Brasil.
- Nome de botao deve indicar o efeito real: "Conferir" confere; "Publicar" grava.
- Separar visualmente selecao, configuracao, confirmacao e execucao.
- Para acoes destrutivas ou gravacao em disco, mostrar consequencia antes da execucao e retorno depois.
- Toda tela nova deve prever estados: inicial/vazio, incompleto, pronto, processando, sucesso, erro e sem resultado, quando aplicavel.
- Evitar cards dentro de cards, decoracao gratuita, hero/landing page, gradientes genericos e layout de marketing dentro do app operacional.
- Otimizar para uso repetitivo: leitura rapida, poucas decisoes simultaneas, acoes proximas do contexto e densidade organizada.

## Checklist Antes de Implementar

Responder mentalmente antes de editar:

- Qual problema operacional a tela resolve?
- Essa funcao pertence ao v4 atual ou e item futuro "disponivel em breve"?
- Qual tela/padrao existente serve de base?
- Quais dados reais ou estados a tela precisa representar?
- Ha risco de confundir selecao com alteracao aplicada?
- Existe acao que grava, renomeia, remove ou altera arquivo no disco?
- Precisa de novo metodo `@Slot` em `flownc/ui/web_bridge.py`?
- O fallback Qt antigo deve ficar intocado, salvo pedido explicito ou compatibilidade necessaria.

## Sincronizacao HTML-App

A UI real e o HTML canonico carregado via QWebEngine. Para mudancas de interface:

- Editar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.
- Atualizar tokens no design system apenas se houver mudanca estrutural de token/componente.
- Usar `flownc/ui/web_shell.py` e `flownc/ui/web_bridge.py` apenas quando a tela precisar conversar com Python.
- Preservar contratos existentes da ponte; adicionar slots pequenos, nomeados pelo efeito do clique.
- Nao implementar UI nova em `main_window.py`, `screens/` ou `components/` exceto manutencao do fallback.

## Validacao

Antes de concluir tarefa visual:

- Comparar a tela final com o contrato visual item a item.
- Verificar responsividade dentro das larguras reais do app desktop.
- Confirmar que textos cabem nos componentes e nao se sobrepoem.
- Rodar os testes adequados ao escopo, normalmente `pytest`; se mexer na ponte ou fluxo real, incluir QA funcional conforme `CONTRIBUTING.md` e protocolos do projeto.
- Registrar qualquer divergencia encontrada como divida de sincronizacao, nao como variacao aceitavel.

## Quando Criar Padrao Novo

Criar componente/padrao novo somente quando:

- nenhum componente existente expressa bem o novo fluxo;
- a repeticao provavel justifica padronizar;
- o comportamento tem estados proprios claros;
- o padrao pode entrar no design system sem quebrar os pilares de clareza, eficiencia, consistencia, seguranca/confianca e produtividade.

Ao criar padrao novo, documentar o minimo necessario no contrato/design system e usar nomes de classes coerentes com a convencao ja existente.
