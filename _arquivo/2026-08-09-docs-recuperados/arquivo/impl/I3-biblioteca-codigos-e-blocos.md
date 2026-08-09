# I3 — Organizar biblioteca em duas seções + botão editar

**Status:** 🔒 Aguarda GATE (I0)
**Grupo:** C — Biblioteca de Códigos
**Referência no PLAN.md:** C2 · `biblioteca-codigos-e-blocos`
**Change OpenSpec:** não criada ainda

---

## O que é

A tela de Códigos (biblioteca) vai ser dividida em duas seções: uma para códigos simples (ex: M09) e outra para blocos de código (várias linhas). Cada item vai ter um botão "Editar" para abrir e corrigir o código salvo. O campo onde o usuário digita o código vai sugerir automaticamente enquanto ele digita.

## O que vai mudar no app

- Tela Códigos dividida: seção "Códigos" e seção "Blocos"
- Botão "Editar" em cada linha da biblioteca
- Campo de código com sugestão automática (autocompletar)
- Quando o usuário digitar um código que não existe, aparece opção "Salvar na biblioteca?"

## O que NÃO muda aqui

O arquivo onde os códigos são salvos (`library.json`) — o formato não muda.

## Quando está pronto

Abrir a tela Códigos e ver as duas seções separadas. Digitar um código no campo e ver sugestões aparecerem. Clicar em Editar e o diálogo abrir com o código pré-preenchido.

## Referências

- PLAN.md: seção C.2, linha C2
- Código atual: `flownc/ui/screens/codigos_screen.py` (linha ~212)
