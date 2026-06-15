"""Renomeacao segura de arquivo no disco para o tipo de edicao "rename".

Diferente de ``inplace_save`` (que reescreve o CONTEUDO de um arquivo), aqui
apenas mudamos o NOME do arquivo no disco, preservando a extensao original e o
conteudo intacto. Garantias:

1. Validacao do nome: recusa vazio e caracteres invalidos no Windows
   (``\\ / : * ? " < > |``) ANTES de tocar o disco.
2. Nao sobrescreve: se o destino ja existir (e nao for o proprio arquivo, em
   comparacao case-insensitive como no Windows), recusa.
3. No-op seguro: se o destino for igual a origem, retorna sucesso sem mexer.
4. Falha nunca silenciada: erros de ``os.rename`` viram ``ResultadoRename`` ok=False.

Para um lote de renomeacoes que possa conter trocas circulares (``1<->2``),
``renomear_em_duas_fases`` move tudo para nomes temporarios unicos e so entao
para os nomes finais, evitando colisao intermediaria.

Funcoes puras/testaveis com ``tmp_path`` (sem Qt). A UI apenas delega.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

CARACTERES_INVALIDOS = set('\\/:*?"<>|')


@dataclass(frozen=True)
class ResultadoRename:
    """Resultado de uma renomeacao, sem excecao silenciosa.

    Attributes:
        ok: True se o arquivo passou a ter o nome desejado (ou ja tinha).
        novo_path: caminho final do arquivo quando ``ok``; None em falha.
        mensagem: descricao legivel (sucesso ou motivo da falha).
    """

    ok: bool
    novo_path: Path | None
    mensagem: str


def nome_invalido(novo_nome_base: str) -> str | None:
    """Retorna a mensagem de erro se o nome for invalido, ou None se valido."""
    nome = novo_nome_base.strip()
    if not nome:
        return "O novo nome nao pode ficar vazio."
    invalidos = sorted(c for c in CARACTERES_INVALIDOS if c in nome)
    if invalidos:
        return f"Nome invalido: nao pode conter {' '.join(invalidos)}"
    return None


def _destino_de(origem: Path, novo_nome_base: str) -> Path:
    """Destino = mesmo diretorio com ``novo_nome + extensao original``."""
    return origem.parent / (novo_nome_base.strip() + origem.suffix)


def renomear_arquivo(origem: Path, novo_nome_base: str) -> ResultadoRename:
    """Renomeia o arquivo no disco preservando a extensao, com seguranca.

    Destino = ``origem.parent / (novo_nome_base + origem.suffix)``. Valida o
    nome, faz no-op se destino == origem, recusa sobrescrever destino existente
    (case-insensitive, como no Windows) e nunca silencia falha de ``os.rename``.
    """
    erro = nome_invalido(novo_nome_base)
    if erro is not None:
        return ResultadoRename(ok=False, novo_path=None, mensagem=erro)

    destino = _destino_de(origem, novo_nome_base)

    # No-op: ja esta com o nome desejado (compara o caminho exato).
    if destino == origem:
        return ResultadoRename(
            ok=True, novo_path=origem, mensagem="Nome inalterado (nada a fazer)."
        )

    # Recusa sobrescrever um arquivo diferente ja existente (case-insensitive).
    if destino.exists() and destino.resolve() != origem.resolve():
        return ResultadoRename(
            ok=False,
            novo_path=None,
            mensagem=(
                f"Ja existe um arquivo chamado '{destino.name}' na pasta. "
                f"O arquivo original NAO foi alterado."
            ),
        )

    try:
        os.rename(origem, destino)
    except OSError as exc:
        return ResultadoRename(
            ok=False,
            novo_path=None,
            mensagem=f"Falha ao renomear '{origem.name}': {exc}",
        )

    return ResultadoRename(
        ok=True, novo_path=destino, mensagem=f"Renomeado para '{destino.name}'."
    )


def renomear_em_duas_fases(
    renomeacoes: list[tuple[Path, str]],
) -> list[ResultadoRename]:
    """Aplica uma lista de ``(origem, novo_nome_base)`` de forma tudo-ou-nada.

    Primeiro VALIDA todo o lote sem tocar o disco (nome invalido, nome final
    repetido, colisao com arquivo existente que nao seja fonte da propria leva).
    Se qualquer entrada falhar a validacao, NADA e movido — assim nunca fica um
    ``.tmp`` orfao nem um estado parcial. Quando o lote esta limpo, executa em
    duas fases (origem -> temp unico -> final) para suportar troca circular
    (``1<->2``). No-ops (destino == origem) ficam no lugar. Retorna um
    ``ResultadoRename`` por entrada, na ordem dada.
    """
    resultados: list[ResultadoRename] = [
        ResultadoRename(ok=True, novo_path=o, mensagem="") for o, _ in renomeacoes
    ]

    # ---- Validacao (sem tocar o disco) ----
    finais: list[Path | None] = [None] * len(renomeacoes)
    fontes = {o.name.lower() for o, _ in renomeacoes}
    cont_final: dict[str, int] = {}
    for o, base in renomeacoes:
        if nome_invalido(base) is None:
            cont_final[_destino_de(o, base).name.lower()] = (
                cont_final.get(_destino_de(o, base).name.lower(), 0) + 1
            )

    erros: dict[int, str] = {}
    for idx, (origem, base) in enumerate(renomeacoes):
        erro = nome_invalido(base)
        if erro is not None:
            erros[idx] = erro
            continue
        final = _destino_de(origem, base)
        finais[idx] = final
        if final == origem:
            continue  # no-op valido
        chave = final.name.lower()
        if cont_final.get(chave, 0) > 1:
            erros[idx] = f"Nome repetido no lote: '{final.name}'."
        elif final.exists() and chave not in fontes:
            erros[idx] = f"Ja existe '{final.name}' na pasta."

    if erros:
        # Tudo-ou-nada: marca as falhas e devolve sem mover nada.
        for idx, (origem, _) in enumerate(renomeacoes):
            if idx in erros:
                resultados[idx] = ResultadoRename(
                    ok=False, novo_path=None, mensagem=erros[idx]
                )
            else:
                resultados[idx] = ResultadoRename(
                    ok=False,
                    novo_path=None,
                    mensagem="Lote nao executado (havia conflito em outra renomeacao).",
                )
        return resultados

    # ---- Execucao em duas fases (lote limpo) ----
    pendentes: list[tuple[int, Path, Path, Path]] = []  # (idx, origem, temp, final)
    for idx, (origem, _) in enumerate(renomeacoes):
        destino = finais[idx]
        assert destino is not None
        if destino == origem:
            resultados[idx] = ResultadoRename(
                ok=True, novo_path=origem, mensagem="Nome inalterado."
            )
            continue
        temp = origem.parent / f".flownc-rename-{idx}.tmp{origem.suffix}"
        pendentes.append((idx, origem, temp, destino))

    movidos: list[tuple[int, Path, Path]] = []  # (idx, temp, final)
    for idx, origem, temp, final in pendentes:
        try:
            os.rename(origem, temp)
        except OSError as exc:
            resultados[idx] = ResultadoRename(
                ok=False,
                novo_path=None,
                mensagem=f"Falha ao renomear '{origem.name}': {exc}",
            )
            continue
        movidos.append((idx, temp, final))

    for idx, temp, final in movidos:
        try:
            os.rename(temp, final)
        except OSError as exc:
            # Falha na 2a fase: devolve o arquivo ao nome original para nao deixar
            # um '.tmp' orfao visivel na pasta do operador.
            origem = renomeacoes[idx][0]
            try:
                os.rename(temp, origem)
                detalhe = f" O arquivo voltou a '{origem.name}'."
            except OSError:
                detalhe = f" ATENCAO: o arquivo ficou como '{temp.name}'."
            resultados[idx] = ResultadoRename(
                ok=False,
                novo_path=None,
                mensagem=f"Falha ao concluir renomeacao para '{final.name}': {exc}.{detalhe}",
            )
            continue
        resultados[idx] = ResultadoRename(
            ok=True, novo_path=final, mensagem=f"Renomeado para '{final.name}'."
        )

    return resultados
