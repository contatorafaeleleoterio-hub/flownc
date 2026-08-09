# I4 — Salvar vários tipos de alteração na configuração

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** C — Biblioteca de Códigos
**Referência no PLAN.md:** C3 · `config-edicao-multitipo`
**Change OpenSpec:** não criada ainda

---

## O que é

Hoje o app só consegue salvar e carregar configurações do tipo "substituição de código". Se o usuário montar uma alteração do tipo "inserir bloco" ou "renomear arquivo", esses tipos são perdidos ao salvar. Isso vai ser corrigido para que todos os 4 tipos de alteração sejam salvos e carregados corretamente.

## O que vai mudar no app

- Configuração salva suporta os 4 tipos: Substituir código, Inserir bloco, Renomear programa, Remover código
- Botão "Salvar este modelo" disponível em cada aba do compositor
- Blocos e renomeações ficam disponíveis na biblioteca de códigos (tela Códigos)

## O que NÃO muda aqui

Os arquivos de programa (.CNC) não são tocados. Só o arquivo de configuração.

## Quando está pronto

Montar uma alteração de "inserir bloco", salvar a configuração, fechar o app, abrir de novo e a alteração ainda estar lá.

## Referências

- PLAN.md: seção C.2, linha C3
- Código atual: `flownc/core/config_store.py` (linha ~119)
