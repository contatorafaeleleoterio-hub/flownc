# PLAN — FlowNC (plano vivo)

Status: **ativo** · última revisão: 2026-07-04 (sessão 10 - finalização)

> **★ PLANO ATUAL = Redesign Geral (5 planos).**
> O plano vivo agora é o conjunto em **`docs/PLANEJAMENTO/REDESIGN-GERAL/`**.
> Comece sempre por **`docs/PLANEJAMENTO/REDESIGN-GERAL/00-VISAO-GERAL.md`**
> (Visão Geral, P1 Manual da Marca, P2 Site v2, P3 Imagens, P4 Painel).

## Onde estamos
- **PLANO-01 (Manual da Marca)**: **CONCLUÍDO** ✅ (Sincronizado e validado no porteiro).
- **PLANO-03 (Imagens e Ativos)**: **CONCLUÍDO** ✅ (100% dos ativos otimizados em WebP na sandbox).
- **PLANO-04 (Melhorias do Painel)**: **CONCLUÍDO** ✅ (Integrado e testado com 257/257 testes pytest verdes).
- **Próximo passo:** Triagem/execução do **PLANO-02 (Página de Vendas v2)** em `site/v2/`.

## Regras de processo (não rediscutir)
- **MOCKUP/CONTRATO PRIMEIRO:** toda mudança visual nasce no DS (`03`/`04`) → contrato `docs/_canonico/01-PAINEL-CONTRATO-VISUAL.html` → app (`flownc/`). Sem "port aproximado"; conferir fidelidade item a item.
- **UI real = HTML no QWebEngine** (`flownc/ui/web_shell.py`); lógica em `flownc/ui/web_bridge.py`.
- **Pausar a cada etapa** e esperar "pode seguir" do Mestre.
- **Verificar sem regressão:** testes pelo venv `flownc/.venv` (PySide6 6.11.1).

---

### Arquivado: plano anterior (Refatoração do Painel 9 itens — concluído)
A refatoração visual monolítica de 9 itens foi superada e finalizada em 02/07/2026. A nova frente de Redesign Geral e fidelidade visual P1-P4 herda a base estabilizada.
