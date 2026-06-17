# Handoff — FlowNC — 2026-06-17 (Sessão: revisão de painel/interações + menu + versionamento)

Status: Decisões de interação fechadas e documentadas (Guia v1.7.0). Mockup do redesign ainda NÃO construído — é o próximo passo.

Feito nesta sessão (tudo no `docs/GUIA-INTERACOES.md`, versionado 1.0→1.7):
- Resolvidos TODOS os ~40 `⚠ A DEFINIR` (decisões marcadas 2026-06-17).
- Stepper numerado → **barra de progresso sutil** (§5.1).
- **Reestruturação do menu** (§3): grupos EDIÇÃO/FERRAMENTAS/REFERÊNCIA + Dashboard; renomes (Lote→Edição em Série, Editor→Editor 2D, Verificar→Verificador em Lote); Códigos/Histórico saem do menu → acessos no Editor em Série; DUAS bibliotecas (Códigos de edição × Biblioteca de Código ISO, §7/§7.1). → atividade `docs/impl/I9`.
- **Multi-pares** na aba Trocar código + botão "Adicionar alterações ao lote" → entra como 1 cartão agrupado (§5.2).
- **4ª aba "Remover código"** confirmada + remoção de palavra de endereço (S→S2000 com aviso por programa) (§5.2).
- **Slide Lote↔Editor 2D** ("mesmo ambiente", botão vira Voltar) + botão da linha "Editor 2D" + prévia hover 15 linhas (§5.4/§6).
- **Regras de conflito REVISADAS** (§5.5): escopo por programa; mesma origem→destinos diferentes em programas diferentes NÃO é conflito (corrige falso-positivo do T01).
- **Salvar/Abrir por aba** (§5.2): saiu do cabeçalho; cada aba tem o seu (Salvar troca/bloco/renomeio/remoção).
- Diretriz: botão "Adicionar" perto dos inputs (posição no mockup).
- **Versionamento** adotado em Guia/CONTEXTO-FLOWNC/IMPLEMENTACOES.
- Fix de alinhamento do topo: `flownc/ui/components/top_bar.py`.
- **I10 favicon** (elemento da logo) registrado ⏸️ para o final.

Onde parou: documentação 100% atualizada; várias dívidas de sincronia mockup/app anotadas no guia.

Próximo passo: construir o mockup (`mockups/painel_final_aprovado.html`) com tudo acima → depois `/opsx:apply`.

Blockers: nenhum.
Arquivos tocados: `docs/GUIA-INTERACOES.md`, `docs/CONTEXTO-FLOWNC.md`, `docs/IMPLEMENTACOES.md`, `docs/impl/I9-*`, `docs/impl/I10-*`, `flownc/ui/components/top_bar.py`, `HANDOFF.md`.
Retomar com: "continuar"
