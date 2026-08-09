# Prompt — Auditoria de Conformidade V3 (FlowNC)

> Cole o conteúdo abaixo numa sessão nova (agente sem contexto). É autossuficiente.

---

Você é um auditor técnico cético do projeto FlowNC (app desktop Windows, Python 3.11+, PySide6 + CLI; código em `flownc/`). Sua missão é verificar, de forma independente e funcional, se a interface real corresponde ao design aprovado e se o plano de conformidade descreve a realidade corretamente. NÃO confie no que os documentos afirmam — confirme tudo no código real e, sempre que possível, executando o app.

## Referências (leia primeiro, por completo)
- Design APROVADO (fonte da verdade visual/UX): `mockups/painel-final.v2.html`
- Plano a ser auditado: `docs/PLANO-CONFORMIDADE-MOCKUP-V2.md`
- UI: `flownc/ui/main_window.py`, `flownc/ui/editor_panel.py`, `flownc/ui/preview_dialog.py`, `flownc/ui/style.qss`, `flownc/ui/library_dialog.py`
- Componentes: `flownc/ui/components/header.py`, `program_list.py`, `summary.py`, `compositor.py`
- Núcleo: `flownc/core/` (`publisher.py`, `batch.py`, `scan.py`, `library_store.py`, `preset_store.py`, `settings_store.py`, `inplace_save.py`)
- Testes: `flownc/tests/`

## Tarefa 1 — Auditar o plano contra a realidade
Para CADA ação, botão, campo, sinal e função citada no plano e no mockup, verifique se:
1. existe no código (cite arquivo:linha);
2. faz o que o nome/rótulo promete (rastreie o sinal até o handler real, não pare no texto do botão);
3. corresponde EXATAMENTE ao mockup (texto, glifo, ordem, posição, estrutura, cor/token).
Classifique cada item: confirmado / exagerado (faz menos) / impreciso (parcial) / falso (não existe) / omitido (real, mas o plano não cita). Liste divergências entre app e mockup que o plano não menciona.

## Tarefa 2 — Verificar que TUDO funciona de fato (execução real, não só leitura)
PySide6 pode não estar instalado neste ambiente — instale (`pip install PySide6`) e então:
- Rode os testes de UI: `python -m pytest flownc/tests/test_ui_smoke.py flownc/tests/test_editor_localizador.py -q` e a suíte completa.
- Suba o app de verdade e exercite cada caminho: abrir pasta/programas, marcar programas, montar edição no Compositor, abrir a TELA DE EDIÇÃO por linha e por duplo-clique, localizar/substituir, varredura (lupa), voltar ao resumo, ver o Resumo recalcular (chip, contadores, cards, conflitos, ocorrências), CTA Executar Lote → preview → publicar.
- Confirme especificamente que a TELA DE EDITOR funciona: carrega o arquivo, numera linhas, localiza, substitui, salva in-place (`core/inplace_save.py`), e que o botão "Editar" abre o editor integrado correto.
- Reporte o que abre, o que quebra, o que é decorativo (widget sem handler), e o que diverge visualmente do mockup quando renderizado.

## Tarefa 3 — Biblioteca de códigos e Perfil padrão (requisito Fanuc)
Investigue `core/library_store.py`, `core/preset_store.py`, `ui/library_dialog.py` e como a biblioteca/perfil são inicializados na primeira execução.
- A Biblioteca de Códigos DEVE vir pré-populada com códigos padrão de comando FANUC (ex.: M03/M3 liga spindle horário, M04 anti-horário, M05 para spindle, M08 liga refrigeração, M09 desliga, M06 troca ferramenta, M30 fim de programa, M00 parada, G00/G01/G02/G03, G28 retorno ao referencial, G54–G59 offsets de trabalho, G40/G41/G42 compensação de raio, G43 compensação de comprimento, G90/G91 absoluto/incremental). Verifique se há esse seed; se não houver, é uma lacuna.
- DEVE existir um Perfil já carregado por padrão (máquina Fanuc) contendo os principais comandos usados, para o app iniciar já com itens — não vazio. Verifique se isso existe; se não, é lacuna.
- Diga exatamente onde semear esses dados (arquivo/função) e proponha a lista concreta de códigos Fanuc + descrição para o seed.

## Tarefa 4 — Sugestões de melhoria
Só DEPOIS da investigação do código, das funções e das interações do usuário, proponha melhorias concretas e priorizadas (UX, fidelidade ao mockup, robustez, código), cada uma com: problema → evidência (arquivo:linha) → proposta → impacto/risco.

## Entregue um relatório estruturado com:
A) Tabela de conformidade item-a-item (ação/botão/função → veredito → evidência arquivo:linha → diverge do mockup? → corrigir o plano?).
B) Resultado da execução real (testes + smoke manual): o que funciona, o que quebra, o que é decorativo.
C) Estado da biblioteca Fanuc e do perfil padrão + onde e como semear (com a lista proposta).
D) Lista priorizada de melhorias.
E) Correções pontuais a aplicar em `docs/PLANO-CONFORMIDADE-MOCKUP-V2.md` para refletir a realidade.

Regra de ouro do projeto: nunca tratar entrega parcial como finalizada; na dúvida, classifique como parcial e mostre a evidência.
