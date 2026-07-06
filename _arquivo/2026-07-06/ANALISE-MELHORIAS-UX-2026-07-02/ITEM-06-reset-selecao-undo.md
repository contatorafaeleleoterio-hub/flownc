# ITEM 06 — Reset automático da seleção + Desfazer em lote (P1)

## 1. Problema / objetivo
Ao "Adicionar alterações aos programas": anexar → atualizar chips → **limpar seleção** → toast com **Desfazer (5s)** que remove exatamente a leva recém-anexada (por id), sem tocar nas anteriores.

## 2. Comportamento atual (arquivo:linha)
- `addEdit` (`01-…html:2304`): cria a edição via `b.createEdit` e mostra toast (2314), mas **não limpa a seleção** depois. **CONFIRMADA — falta o reset.**
- Toast atual (`toast()` 2546) é informativo, **sem ação Desfazer**. **CONFIRMADA.**
- `undoLastSave()` está "reservado (ainda não implementado)" na ponte (`07-ARQUITETURA.md:68`). **CONFIRMADA — não há undo em lote.**

## 3. Componentes envolvidos
`addEdit` (2304), `toast` (2546), ponte `createEdit`/`removeEdit`.

## 4. Arquivos envolvidos
`01-PAINEL-CONTRATO-VISUAL.html`, `flownc/ui/web_bridge.py` (retornar ids da leva; permitir remover por leva), DS (toast com ação/snackbar).

## 5. Estados envolvidos
`selectedProgramIds` (limpar após anexar) e a **leva** de edições criadas (ids retornados por `createEdit`) para o Desfazer.

## 6. Impactos
- **Área de Trabalho:** ✅ seleção zera + snackbar com Desfazer.
- **Editor:** ❌.
- **Execução:** ❌ (é antes da execução).

## 7. Dependências
Depende de **10** (anexação por leva estável). Usa o snackbar do DS.

## 8. Riscos / regressão
`createEdit` hoje retorna o estado completo (2311), não os ids da leva. Precisa expor os ids criados para o undo remover exatamente eles. Risco: undo remover edições anteriores se identificar por tipo em vez de id.

## 9. Migração / alteração arquitetural
`createEdit` passa a retornar (no estado ou em campo) os `editId`s recém-criados; novo método/param de undo em lote (ou reutilizar `removeEdit` por id). Justificada.

## 10. Melhorias adicionais
O snackbar de 5s é padrão do DS a criar/confirmar (item 1/DS). Também aplicar o mesmo Desfazer para outras ações em lote (critério global de aceite).

## 11. Validar com o Mestre
- Confirmar limpar seleção **após Adicionar** e **após Executar** (spec pede ambos).
- Duração do Desfazer: 5s ok?
