# FlowNC — Remoção de Códigos Independente + Espelhamento de Pasta de Programas

## Contexto
Duas atualizações no fluxo do Lote solicitadas pelo Mestre para otimizar cliques e separar responsabilidades:

1. **Remoção de Códigos Independente:** Extrair a funcionalidade de remover códigos da aba "Trocar código" do compositor. Ela se torna a 4ª aba ("🗑 Remover código") no compositor da tela de Lote. Edições geradas terão `tipo="delete"` (em vez de `tipo="swap"` com `remover=True`).
2. **Dinâmica de Visualização como Espelho de Pasta:** A lista de programas na coluna direita passa a monitorar e espelhar automaticamente em tempo real a pasta configurada (armazenada em `working_dir` nas configurações), com watcher de filesystem, indicador de pasta com botão "Trocar pasta", campo de busca para filtrar arquivos, navegação por digitação rápida (type-ahead), botão flutuante "Voltar ao topo" e atalhos de teclado.

---

## Arquivos a alterar
- `flownc/ui/components/compositor_v4.py` — Adicionar a 4ª aba no compositor, reestruturar campos e desativar `com_remover` da aba Trocar Código.
- `flownc/core/config_store.py` — Adicionar suporte ao tipo `"delete"` e implementar migração retroativa transparente.
- `flownc/ui/screens/lote_screen.py` — Tratar exibição do cartão `"delete"` na fórmula e ajustar modal de conferência.
- `flownc/ui/components/program_list_v4.py` — Implementar espelho de pasta, watcher, busca, type-ahead, botão flutuante e atalhos.
- `flownc/ui/main_window.py` — Inicializar a lista de programas com `working_dir` e conectar sinal para persistir novos diretórios escolhidos.
- `flownc/ui/style.qss` — Estilos para destaque de foco, barra de busca e botão "Voltar ao topo".
- `mockups/FlowNC_painel_final_aprovado.html` — Atualizar mockup do compositor (4ª aba) e da lista de programas (caminho da pasta, busca e botão topo).

---

## 1. Remoção de Códigos Independente (compositor_v4.py & config_store.py)

### compositor_v4.py
- Modificar a dataclass `Edicao` adicionando `codigo_remover: str = ""` e marcando `remover: bool = False` como deprecada.
- Adicionar o método `_build_delete(self) -> QWidget` que cria a interface da 4ª aba contendo o seletor `self.drop_remover = LibDropdown(placeholder="Selecione o código")` e uma etiqueta explicativa.
- Em `_build()`, adicionar a aba com o título `"🗑 Remover código"`.
- Atualizar `_montar_edicao()`, `_refresh_add()`, `carregar_edicao()`, e `troca_atual()` para manipular a remoção por meio do `tipo="delete"` e da propriedade `codigo_remover`.
- Modificar a criação de `self.drop_destino` na aba 0 para ter `com_remover=False`.

### config_store.py
- Permitir serialização e desserialização de edições de `tipo="delete"`.
- Na leitura (`_edicao_from_dict`), migrar dados antigos automaticamente:
  - Se `tipo == "swap"` e `remover == True`, converter em `tipo="delete"` com `codigo_remover = origem` e `remover = False`.
- Permitir salvar arquivos de configuração para `tipo="delete"` adicionando-os aos tipos permitidos.

---

## 2. Apresentação no Cartão e Conferência (lote_screen.py)

- No método estático `_formula(ed: Edicao)`:
  - Adicionar formatação do tipo `"delete"`: `🗑 <b>{ed.codigo_remover}</b> → <span style='color:{theme.COLOR_DANGER};'>remover</span>`.
- Atualizar a verificação no orquestrador do lote para contar as ocorrências a serem removidas utilizando a busca do código de remoção correspondente.

---

## 3. Visualização e Sincronização de Pasta (program_list_v4.py & main_window.py)

### program_list_v4.py
- **Monitoramento em Tempo Real:**
  - Instanciar e gerenciar `self._watcher = QFileSystemWatcher()`.
  - Método `set_pasta_monitorada(self, pasta: Path) -> None` que remove caminhos monitorados antigos, adiciona a nova pasta e dispara a leitura.
  - Implementar fallback usando `QTimer` a cada 5 segundos para garantir atualização em pastas de rede onde o watcher possa falhar.
  - Método `_sync_from_disk()` para varrer a pasta e atualizar a lista interna preservando a marcação de seleção dos arquivos que persistem.
- **Foco Visual:**
  - Métodos `focusInEvent` e `focusOutEvent` atualizando a propriedade `focused` e chamando `_repolish(self)` para ativar a estilização de borda azul.
- **Filtragem e Busca:**
  - Inserir campo `QLineEdit` (`self._busca`) com placeholder `"🔍 Buscar programa..."`.
  - Implementar filtragem em tempo real conectando ao sinal `textChanged`, alterando a visibilidade (`setVisible`) das linhas que não batem com o texto.
- **Type-Ahead:**
  - Capturar teclas in `keyPressEvent`, acumulando em `self._type_buffer` e localizando o primeiro arquivo cujo nome inicie com o termo buscado. Rolar até o widget usando `self._scroll.ensureWidgetVisible()`. Um timer de 500ms limpa o buffer.
- **Atalhos e Botão de Topo:**
  - Adicionar botão `BtnToTop` (`↑ Topo`) no canto da lista, que aparece dinamicamente via evento do scrollbar vertical.
  - Registrar shortcuts locais para `Ctrl+A` (marcar todos), `Ctrl+D` (desmarcar todos) e `Ctrl+F` (focar busca).

### main_window.py
- Na inicialização (`_load_state()`), configurar a pasta monitorada lendo `self._settings.working_dir`. Se vazio, adotar `Path.cwd()` como padrão de contingência.
- Conectar o sinal `pasta_alterada` de `ProgramListV4` a uma função interna que atualiza `self._settings.working_dir` e aciona `save_settings(app_paths.settings_path(), self._settings)`.

---

## Verificação
- Executar testes automatizados com `pytest` (200+ testes devem passar).
- Escrever testes em `test_ui_smoke.py` para as novas abas, migração de configurações de remoção e comportamento da listagem em tempo real.
- Realizar teste manual: criar/alterar arquivos na pasta configurada pelo Windows Explorer e confirmar atualização visual instantânea; remover códigos CNC pela aba do compositor no lote de testes.
