# PLAN — FlowNC (plano vivo)

Status: **ativo** · última revisão: 2026-06-29

> **★ PLANO ATUAL = Refatoração do Painel (9 itens).**
> O plano vivo agora é o conjunto em **`docs/PLANEJAMENTO/REFATORACAO-2026-06-29/`**.
> Comece sempre por **`docs/PLANEJAMENTO/REFATORACAO-2026-06-29/00-INDICE-E-ANALISE.md`**
> (mapa dos 9 itens, ordem, dependências, decisões fechadas). Trabalhe **um item por vez**,
> abrindo só o `ITEM-0X-*.md` correspondente.

## Onde estamos
Próximo passo: **ITEM-01 (performance)** — medir o baseline primeiro. Ordem sugerida: 1→2→3→4→5→6→7→8→9.
Nada de código alterado ainda nesta frente; sessão anterior foi de mapeamento/planejamento.

## Itens (resumo — detalhe em cada `ITEM-0X-*.md`)
1. **Performance** — CodeMirror 6 + cache no Python + lista virtualizada + medição antes/depois.
2. **Bug de seleção** — desmarcar continua "editando"; auditoria de estado.
3. **Reset automático após executar** — zera edições + indicadores.
4. **Botão "Limpar edições"** — reset manual completo.
5. **Coluna "Editado"** — indicador ✓ discreto por programa.
6. **Acesso rápido a modelos salvos** — popover; botão salvar acende em laranja.
7. **Config inicial** — 5 máquinas MAQ-01..05 + semear biblioteca de snippets.
8. **Seletor de comando** — Fanuc/Siemens/Haas/Mazak real, ligado à biblioteca/regras por máquina (depende do 7).
9. **Menu do usuário** — remover "Rafael", estado neutro pré-login.

## Regras de processo (não rediscutir)
- **MOCKUP/CONTRATO PRIMEIRO:** toda mudança visual nasce no DS (`03`/`04`) → contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` → app (`flownc/`). Sem "port aproximado"; conferir fidelidade item a item.
- **UI real = HTML no QWebEngine** (`flownc/ui/web_shell.py`); lógica em `flownc/ui/web_bridge.py`.
- **Pausar a cada etapa** e esperar "pode seguir" do Mestre.
- **Verificar sem regressão:** testes pelo venv `flownc/.venv` (PySide6 6.11.1).

## ⚠️ Material que NÃO vale mais (ignorar no histórico do git e em _descarte/)
- `mockups/painel_final_aprovado.html` e quaisquer mockups fora de `docs/_canonico/` → **descartados**.
- Change OpenSpec `mockup-redesign-lote` e planos antigos de "Editor 2D" / "Integração Editor 2D" → **superados** por esta refatoração.
- **Nunca** reconstruir tarefas a partir do histórico do git; a verdade está em `HANDOFF.md` + este PLAN + a pasta `REFATORACAO-2026-06-29/`.

---

### Arquivado: plano anterior (Editor 2D — concluído/superado)
O plano de "Integração e Validação do Editor 2D (Python/Backend)" foi consolidado no contrato canônico
e está superado por esta refatoração. Se houver pendência real de ponte `openEditor`/`saveEditor`, ela
reaparece dentro do **ITEM-01/ITEM-02**; não tratar como frente separada.
