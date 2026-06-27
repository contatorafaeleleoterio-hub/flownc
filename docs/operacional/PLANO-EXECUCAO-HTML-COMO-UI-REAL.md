# Plano de execucao - HTML contrato como UI real

status: pronto
data: 2026-06-26
objetivo: fazer o app FlowNC renderizar diretamente o contrato visual aprovado em `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`, eliminando ports aproximados de HTML/CSS para QWidgets/QSS.

## 1. Decisao central

O HTML aprovado deixa de ser apenas mockup e passa a ser a superficie real da interface.

Arquitetura alvo:

```text
Contrato HTML aprovado
        |
        v
QWebEngineView no app PySide6
        |
        v
QtWebChannel
        |
        v
Backend Python existente
```

Consequencias obrigatorias:

- Nao recriar o layout do contrato em `QWidget`, `QFrame` ou QSS.
- Nao aceitar implementacao "parecida" como concluida.
- Renderizar no app o mesmo HTML/CSS aprovado no contrato.
- Manter Python como dono de arquivos, scan, matcher, publicacao, historico, renomear e seguranca.
- Usar JavaScript apenas para renderizacao, coleta de intencoes do usuario e comunicacao com Python.

## 2. Fontes de verdade

- Contrato visual: `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.
- Contexto canonico: `docs/_canonico/02-CONTEXTO-FLOWNC.md`.
- Guia de interacoes: `docs/_canonico/09-GUIA-INTERACOES.md`.
- Codigo do app: `flownc/`.
- Plano vivo de release: `PLAN.md`.
- Estado entre sessoes: `HANDOFF.md`.

Regra de protecao:

- Alterar documentos canonicos somente quando a fase exigir e a mudanca for duradoura.
- Registrar no documento canonico apenas decisao, contrato ou aprendizado estavel.
- Nao mover material para `_descarte/` durante este plano, salvo pedido explicito.

## 3. Principios obrigatorios

1. Usar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` como fonte unica visual.
2. Carregar o contrato no app, em vez de interpreta-lo e reimplementa-lo.
3. Fazer toda mudanca visual primeiro no contrato.
4. Tratar toda divergencia visual como defeito bloqueante.
5. Usar testes funcionais para validar comportamento, nao aparencia.
6. Aprovar visual somente com comparacao por screenshot.
7. Documentar excecoes de pixel por estado, viewport e ambiente.
8. Preservar a regra de negocio no Python.
9. Impedir dois sistemas visuais concorrentes ao final da migracao.

## 4. Glossario operacional

- Contrato: arquivo HTML canonico `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html`.
- Web UI: UI real carregada em `QWebEngineView`.
- Bridge: objeto Python exposto ao JavaScript via `QtWebChannel`.
- Estado JSON: objeto serializavel que descreve tela, programas, edicoes, selecao, contadores, avisos e modais.
- Baseline: screenshot aprovado usado como referencia visual automatizada.
- Legado visual: telas, componentes e QSS que tentam reproduzir manualmente o contrato em QWidgets.

## 5. Gate 0 - Preparacao e congelamento [CRITICO]

Objetivo: impedir que agentes continuem fazendo port manual antes da prova tecnica.

### Passos

1. Declarar este plano como estrategia oficial para a migracao da UI.
   - Conclusao: este arquivo existe com `status: pronto`.
   - Verificacao: abrir este arquivo e confirmar o campo `status: pronto`.
   - Se falhar: parar e ajustar o cabecalho antes de executar qualquer fase.

2. Criar uma change OpenSpec chamada `usar-html-contrato-como-ui-real`.
   - Conclusao: existe pasta da change em `openspec/changes/usar-html-contrato-como-ui-real/`.
   - Verificacao: executar o validador OpenSpec usado no projeto para confirmar que a change e valida.
   - Se falhar: corrigir a change antes de tocar em `flownc/`.

3. Registrar a decisao de Web UI embarcada em `docs/_canonico/02-CONTEXTO-FLOWNC.md`.
   - Conclusao: o contexto canonico afirma que o contrato HTML sera carregado no app via WebEngine.
   - Verificacao: buscar no contexto canonico por `QWebEngineView` ou `Web UI embarcada`.
   - Se falhar: parar e consolidar a decisao antes de continuar.

4. Marcar a UI atual em QWidgets como legado temporario durante a migracao.
   - Conclusao: o contexto canonico ou a change OpenSpec diz que QWidgets continuam apenas como fallback temporario.
   - Verificacao: confirmar que a regra menciona "legado temporario" e "nao criar novo port visual".
   - Se falhar: corrigir a documentacao antes de abrir trabalho tecnico.

5. Bloquear novos ajustes visuais em `flownc/ui/style.qss` que copiem o contrato manualmente.
   - Conclusao: a change OpenSpec ou o contexto canonico contem essa restricao.
   - Verificacao: confirmar que qualquer alteracao visual futura deve nascer no contrato HTML.
   - Se falhar: interromper a migracao e registrar a restricao.

## 6. Gate 1 - Prova tecnica minima [CRITICO]

Objetivo: provar que PySide6 consegue exibir o contrato HTML real dentro do app.

### Passos

1. Verificar se o ambiente `flownc/.venv` possui `PySide6.QtWebEngineWidgets`.
   - Conclusao: um import de `QWebEngineView` executa sem erro dentro do venv.
   - Verificacao: rodar um comando Python no venv importando `PySide6.QtWebEngineWidgets`.
   - Se falhar: instalar ou ajustar a dependencia antes de implementar o shell.

2. Criar o shell experimental `flownc/ui/web_shell.py`.
   - Conclusao: o arquivo existe e define uma janela minima com `QWebEngineView`.
   - Verificacao: abrir o arquivo e confirmar que ele carrega uma URL local.
   - Se falhar: nao alterar telas existentes; corrigir o shell isolado.

3. Carregar `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` no shell experimental.
   - Conclusao: a URL local aponta para o contrato canonico.
   - Verificacao: executar o shell e confirmar que o contrato aparece.
   - Se falhar: investigar path local, permissao, base URL e carregamento offline.

4. Confirmar o carregamento offline de assets, fontes e logo.
   - Conclusao: a tela aparece sem elementos faltando quando a rede esta indisponivel.
   - Verificacao: revisar console do WebEngine e screenshot do shell.
   - Se falhar: corrigir referencias de assets no contrato ou empacotar assets locais.

5. Abrir a janela experimental no tamanho alvo do app.
   - Conclusao: o viewport do shell usa dimensoes equivalentes ao app desktop atual.
   - Verificacao: comparar screenshot do shell com screenshot do contrato aberto no navegador no mesmo viewport.
   - Se falhar: corrigir tamanho inicial, escala ou politica de DPI.

6. Capturar evidencias da prova tecnica.
   - Conclusao: existe screenshot do shell e anotacao do resultado na change OpenSpec.
   - Verificacao: localizar o screenshot e a nota de execucao.
   - Se falhar: repetir a prova e registrar a evidencia.

Regra de parada:

- Se o contrato nao renderizar dentro de `QWebEngineView`, parar a migracao.
- Nao voltar automaticamente para port manual em QWidgets.
- Investigar WebEngine, caminhos locais, assets, fontes, escala e empacotamento.

## 7. Gate 2 - Contrato visual controlado por estado [CRITICO]

Objetivo: transformar o HTML em casca real controlavel pelo Python sem mudar o visual aprovado.

### Passos

1. Identificar no contrato todos os dados mockados.
   - Conclusao: existe lista de campos mockados para programas, chips, estados, contadores, historico e biblioteca.
   - Verificacao: revisar a lista contra o HTML canonico.
   - Se falhar: nao editar JavaScript; completar o inventario.

2. Criar a funcao JavaScript `window.FlowNC.render(state)`.
   - Conclusao: a funcao existe e recebe um objeto de estado.
   - Verificacao: chamar a funcao manualmente no console com estado minimo.
   - Se falhar: corrigir a inicializacao de `window.FlowNC`.

3. Extrair dados fixos para um estado demo inicial.
   - Conclusao: o HTML renderiza a partir de um objeto de estado, nao de valores espalhados como fonte definitiva.
   - Verificacao: trocar um valor no estado demo e confirmar que a tela muda.
   - Se falhar: localizar os dados ainda fixos e mover para o estado.

4. Preservar classes CSS, tokens e estrutura visual do contrato.
   - Conclusao: diff visual entre antes e depois fica zerado ou documentado.
   - Verificacao: comparar screenshots do contrato antes e depois da extracao de estado.
   - Se falhar: reverter apenas a alteracao visual indevida e manter a extracao de dados.

5. Definir o contrato JSON inicial.
   - Conclusao: existe documento ou bloco na change descrevendo campos, tipos e significado do estado.
   - Verificacao: validar que cada tela necessaria tem campos suficientes.
   - Se falhar: completar o contrato JSON antes da bridge.

Estado JSON minimo esperado:

```json
{
  "version": 1,
  "screen": "lote",
  "folder": "C:\\CNC\\FUROS",
  "programs": [],
  "edits": [],
  "selectedProgramIds": [],
  "summary": {
    "programsWithEdits": 0,
    "plannedEdits": 0,
    "warnings": 0
  },
  "modal": null
}
```

## 8. Gate 3 - Ponte Python/JavaScript [CRITICO]

Objetivo: conectar a Web UI ao backend Python sem duplicar regra de negocio.

### Passos

1. Criar a classe Python `FlowNCBridge`.
   - Conclusao: a classe existe em modulo de UI ou integracao claramente nomeado.
   - Verificacao: importar a classe em teste ou comando isolado.
   - Se falhar: corrigir imports e dependencias antes de registrar no WebChannel.

2. Registrar `FlowNCBridge` no `QtWebChannel`.
   - Conclusao: o JavaScript consegue acessar o objeto exposto pela bridge.
   - Verificacao: executar chamada simples do HTML para Python e registrar retorno.
   - Se falhar: revisar inicializacao do canal, nomes expostos e carregamento do script `qwebchannel.js`.

3. Implementar `pickFolder()`.
   - Conclusao: o clique no HTML abre seletor de pasta nativo e atualiza o estado.
   - Verificacao: selecionar pasta real e confirmar que o caminho aparece no estado.
   - Se falhar: manter estado anterior e exibir erro controlado.

4. Implementar `addPrograms(paths)`.
   - Conclusao: arquivos reais entram no estado como programas.
   - Verificacao: adicionar ao menos um programa CNC e confirmar lista renderizada.
   - Se falhar: retornar erro por arquivo invalido sem quebrar a tela.

5. Implementar `selectProgram(id, selected)`.
   - Conclusao: selecao no HTML altera `selectedProgramIds`.
   - Verificacao: selecionar e desselecionar um programa e confirmar contadores.
   - Se falhar: preservar selecao anterior e registrar erro.

6. Implementar `createEdit(payload)`.
   - Conclusao: uma edicao valida entra em `edits`.
   - Verificacao: criar edicao de cada tipo suportado e confirmar chips/contadores.
   - Se falhar: devolver validacao estruturada para o HTML.

7. Implementar `removeEdit(editId)`.
   - Conclusao: remover uma edicao atualiza chips e resumo.
   - Verificacao: criar uma edicao, remover e confirmar que ela sumiu do estado.
   - Se falhar: preservar estado anterior.

8. Implementar `openEditor(programId)`.
   - Conclusao: o editor abre com conteudo do programa selecionado.
   - Verificacao: abrir programa real e comparar conteudo carregado com o arquivo.
   - Se falhar: exibir erro e manter tela atual.

9. Implementar `saveEditor(programId, content)`.
   - Conclusao: salvar editor grava conteudo pelo fluxo Python existente.
   - Verificacao: editar arquivo temporario e confirmar conteudo no disco.
   - Se falhar: nao sobrescrever arquivo e retornar erro.

10. Implementar `runCheck(payload)`.
    - Conclusao: Conferir usa a mesma cadeia logica da Publicacao.
    - Verificacao: comparar resultado da conferencia com simulacao esperada.
    - Se falhar: bloquear publicacao e mostrar erro.

11. Implementar `publish()`.
    - Conclusao: Publicar executa alteracoes reais pelo backend existente.
    - Verificacao: publicar em copia controlada e confirmar arquivos alterados.
    - Se falhar: acionar caminho de erro existente e manter historico honesto.

12. Implementar `undoLastSave()`.
    - Conclusao: desfazer reverte a ultima gravacao quando o backend suportar.
    - Verificacao: publicar em copia controlada, desfazer e comparar arquivo.
    - Se falhar: bloquear acao e explicar indisponibilidade ao usuario.

Regra de seguranca:

- Nenhuma regra critica pode existir apenas em JavaScript.
- A bridge recebe intencoes; Python valida e decide.

## 9. Gate 4 - Migracao vertical da tela Lote [CRITICO]

Objetivo: substituir a tela de Lote atual por Web UI real, mantendo o backend existente.

### Passos

1. Criar flag temporaria `FLOWNC_WEB_UI=1`.
   - Conclusao: a nova UI abre somente quando a flag esta ativa.
   - Verificacao: abrir o app com e sem a flag e confirmar telas diferentes.
   - Se falhar: manter a UI antiga como padrao e corrigir o roteamento.

2. Mapear `ProgramListV4` para estado JSON.
   - Conclusao: lista de programas renderiza no HTML a partir do estado.
   - Verificacao: importar programas reais e confirmar nomes, paths e selecao.
   - Se falhar: corrigir adaptador de estado sem mudar o HTML visual.

3. Mapear `CompositorV4` para estado JSON.
   - Conclusao: abas e campos de edicao renderizam no HTML a partir do estado.
   - Verificacao: preencher Substituir, Inserir, Renomear e Remover.
   - Se falhar: corrigir serializacao de campos.

4. Mapear gavetas inline para estado JSON.
   - Conclusao: abrir uma gaveta mostra dados corretos do programa.
   - Verificacao: abrir gaveta em programa com chips e conferir conteudo.
   - Se falhar: manter gaveta fechada e registrar erro de renderizacao.

5. Mapear rodape e resumo para estado JSON.
   - Conclusao: contadores refletem programas, edicoes, avisos e selecao.
   - Verificacao: comparar contadores com o estado Python.
   - Se falhar: bloquear avancos ate corrigir contagem.

6. Ligar importacao de programas reais ao HTML.
   - Conclusao: usuario escolhe arquivos e os ve na Web UI.
   - Verificacao: importar amostra real e confirmar lista renderizada.
   - Se falhar: retornar erro controlado e preservar estado anterior.

7. Ligar chips, conflitos, selecao e resumo.
   - Conclusao: interacoes alteram estado e renderizacao sem recarregar a janela.
   - Verificacao: criar conflito, selecionar programa e conferir aviso/contador.
   - Se falhar: corrigir reducer/adaptador de estado.

8. Ligar modal de Conferir/Publicar.
   - Conclusao: modal mostra preflight, progresso e resultado final.
   - Verificacao: executar Conferir e Publicar em pasta de teste.
   - Se falhar: bloquear Publicar e mostrar erro rastreavel.

9. Confirmar renomeacao real no disco.
   - Conclusao: Renomear altera o nome do programa no disco e preserva extensao.
   - Verificacao: publicar renomeacao em copia controlada e listar arquivo resultante.
   - Se falhar: interromper a fase e corrigir backend/adaptador.

10. Executar testes funcionais.
    - Conclusao: `pytest` passa no venv `flownc/.venv`.
    - Verificacao: rodar a suite definida para o projeto.
    - Se falhar: corrigir regressao antes da fase visual automatizada.

## 10. Gate 5 - Teste visual automatizado [CRITICO]

Objetivo: criar trava objetiva contra divergencia visual.

### Passos

1. Criar comando unico de validacao visual.
   - Conclusao: existe comando documentado para gerar/comparar screenshots.
   - Verificacao: executar o comando localmente.
   - Se falhar: corrigir setup antes de gerar baseline.

2. Capturar baseline do contrato.
   - Conclusao: screenshots de referencia ficam versionados por viewport e estado.
   - Verificacao: localizar arquivos baseline no diretorio definido.
   - Se falhar: ajustar fixture, viewport ou estado.

3. Capturar screenshots da Web UI.
   - Conclusao: a UI embarcada ou equivalente web gera screenshots comparaveis.
   - Verificacao: comparar dimensoes, escala e conteudo das imagens.
   - Se falhar: corrigir ambiente de renderizacao.

4. Comparar screenshots com `maxDiffPixels: 0`.
   - Conclusao: o comando falha quando ha pixel divergente.
   - Verificacao: introduzir diferenca controlada e confirmar falha.
   - Se falhar: corrigir comparador.

5. Documentar tolerancia minima quando houver ruido inevitavel.
   - Conclusao: tolerancia contem motivo, ambiente, viewport e estado afetado.
   - Verificacao: revisar documento de tolerancias antes de aceitar baseline.
   - Se falhar: voltar para `maxDiffPixels: 0`.

Estados obrigatorios:

- Lote vazio.
- Lote com programas sem edicao.
- Lote com programas selecionados.
- Aba Substituir preenchida.
- Aba Inserir preenchida.
- Aba Renomear preenchida.
- Aba Remover preenchida.
- Chips na linha do programa.
- Gaveta inline aberta.
- Conflito/aviso ambar.
- Modal de confirmacao.
- Modal de progresso.
- Relatorio final.
- Rail aberto.
- Rail colapsado.
- Verificador em Lote.
- Editor lateral aberto.

## 11. Gate 6 - Migracao das demais telas

Objetivo: completar a substituicao gradual das telas Qt por telas HTML reais.

Ordem obrigatoria:

1. Migrar Verificador em Lote.
   - Conclusao: a tela renderiza pelo contrato HTML e usa backend Python.
   - Verificacao: executar fluxo real da tela e screenshot baseline.
   - Se falhar: manter tela antiga atras da flag e corrigir a Web UI.

2. Migrar Editor.
   - Conclusao: editor lateral ou tela de editor usa Web UI para superficie visual.
   - Verificacao: abrir, editar, salvar e comparar arquivo em copia controlada.
   - Se falhar: bloquear salvamento pela Web UI ate corrigir.

3. Migrar Biblioteca de Codigos.
   - Conclusao: biblioteca renderiza estados reais pelo contrato.
   - Verificacao: abrir biblioteca, pesquisar/selecionar item e validar screenshot.
   - Se falhar: preservar fluxo antigo temporariamente.

4. Migrar Historico.
   - Conclusao: historico renderiza registros reais pelo contrato.
   - Verificacao: gerar evento real e confirmar exibicao na Web UI.
   - Se falhar: corrigir adaptador de historico.

5. Migrar rail, topbar e rodape global.
   - Conclusao: superficies globais relevantes estao no HTML/CSS aprovado.
   - Verificacao: comparar screenshots com rail aberto e colapsado.
   - Se falhar: manter apenas infraestrutura Qt invisivel e corrigir contrato/Web UI.

## 12. Gate 7 - Remocao do legado visual [CRITICO]

Objetivo: impedir dois sistemas visuais concorrentes.

### Passos

1. Remover telas antigas substituidas por Web UI.
   - Conclusao: componentes visuais Qt substituidos nao sao importados pelo app.
   - Verificacao: buscar referencias aos componentes removidos.
   - Se falhar: remover import ou manter com justificativa temporaria documentada.

2. Remover QSS visual legado sem uso.
   - Conclusao: `flownc/ui/style.qss` nao contem copia manual do contrato para superficies migradas.
   - Verificacao: buscar seletores sem uso e rodar app.
   - Se falhar: manter somente regras comprovadamente usadas por infraestrutura.

3. Manter infraestrutura PySide necessaria.
   - Conclusao: restam janela, menus nativos se houver, WebEngine, bridge e dialogs de arquivo.
   - Verificacao: revisar arvore `flownc/ui/` e imports principais.
   - Se falhar: classificar cada restante como infraestrutura ou legado pendente.

4. Atualizar testes dependentes de widgets antigos.
   - Conclusao: testes validam comportamento e estado, nao detalhes de QWidgets removidos.
   - Verificacao: executar `pytest`.
   - Se falhar: adaptar testes sem reduzir cobertura de fluxo real.

5. Atualizar documentacao operacional.
   - Conclusao: docs explicam que o contrato visual e executavel, nao referencia a copiar.
   - Verificacao: buscar termos que ainda orientem port manual para QWidgets.
   - Se falhar: corrigir docs antes de fechar a change.

## 13. Gates de qualidade por fase

Nenhuma fase visual fecha sem:

- `pytest` verde no venv `flownc/.venv`.
- `ruff` verde no escopo alterado.
- `mypy` verde no escopo atual, quando aplicavel ao modulo tocado.
- Screenshot visual aprovado.
- Smoke manual no EXE quando a fase tocar distribuicao ou PyInstaller.

Nenhuma mudanca visual e aceita se:

- Alterar app antes do contrato.
- Recriar componente HTML em QWidgets por aproximacao.
- Ignorar diferenca de espacamento, cor ou tipografia.
- Passar somente em teste funcional.
- Nao tiver snapshot do estado afetado.
- Deixar regra critica somente em JavaScript.

## 14. Riscos e respostas

### Risco: `QWebEngineView` aumentar o tamanho do executavel

- Resposta: medir impacto no PyInstaller durante a prova tecnica.
- Verificacao: comparar tamanho de `flownc/dist/FlowNC/FlowNC.exe` antes e depois.
- Parada segura: nao migrar outras telas antes de aceitar o custo de distribuicao.

### Risco: comunicacao JS/Python virar bagunca

- Resposta: usar uma bridge unica com contrato JSON versionado.
- Verificacao: garantir que cada metodo da bridge recebe payload estruturado e retorna estado ou erro estruturado.
- Parada segura: recusar novos metodos ad hoc fora da bridge.

### Risco: regra de negocio escapar para JavaScript

- Resposta: restringir JavaScript a renderizacao e coleta de intencoes.
- Verificacao: revisar funcoes JS e confirmar que validacao critica esta no Python.
- Parada segura: mover regra para Python antes de aceitar a fase.

### Risco: screenshots variarem por ambiente

- Resposta: fixar viewport, fontes, escala, tema, SO/runner e tolerancia documentada.
- Verificacao: rodar comparacao duas vezes no mesmo ambiente e confirmar estabilidade.
- Parada segura: nao versionar baseline instavel.

### Risco: HTML atual misturar demo, comportamento e visual

- Resposta: extrair estado sem alterar classes, tokens ou estrutura visual.
- Verificacao: comparar screenshot antes/depois da extracao.
- Parada segura: reverter alteracao visual e repetir extracao em passos menores.

## 15. Entregaveis finais

- App desktop carregando o contrato HTML como UI real.
- Bridge Python/JavaScript documentada.
- Estados JSON versionados.
- Suite de screenshots baseline.
- Comando unico de validacao visual.
- Build PyInstaller funcionando.
- Documentacao atualizada explicando que o contrato visual e executavel.
- Ausencia de port paralelo do painel em QWidgets para superficies migradas.

## 16. Definicao de pronto

O trabalho so esta pronto quando:

```text
Contrato HTML aprovado = UI renderizada no app
```

Comprovacoes obrigatorias:

- O app usa diretamente o HTML/CSS canonico.
- A comparacao visual automatica passa.
- Os testes funcionais do fluxo real passam.
- O EXE abre e executa fluxo principal quando a fase tocar distribuicao.
- Nao existe implementacao visual paralela em QWidgets para o painel migrado.
- A documentacao canonica e operacional descreve a Web UI como caminho oficial.
