"""Bridge Python/JavaScript da Web UI experimental.

A bridge recebe intencoes da Web UI (cliques, selecoes) e devolve estado JSON
versionado. Regra critica permanece em Python/backend; o JavaScript so renderiza
estado e coleta interacoes (Gate 3 do plano HTML-como-UI-real).
"""
from __future__ import annotations

import json
import shutil
import threading
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from typing import Any

from PySide6.QtCore import QObject, QTimer, Signal, Slot
from PySide6.QtWidgets import QFileDialog

from core.folder_monitor import FolderMonitor
from core.file_handler import read_file
from core.inplace_save import salvar_no_lugar
from core.matcher import find_spans
from core.models import Mode, StatusAlteracao
from core.rename_file import nome_invalido, renomear_em_duas_fases
from ui.components.compositor_v4 import Edicao
from ui.lote_scan import aplicar_edicoes_no_programa, scan_lote, track_renomeacoes

# Extensoes reconhecidas como programas CNC (espelha program_list_v4._CNC_EXTS).
_CNC_SUFFIXES = {
    ".nc", ".txt", ".iso", ".ptp", ".min", ".mpf", ".cnc", ".prg", ".eia",
    ".tap", ".gcode", ".ngc", ".spf", ".h", ".pgm", ".din", ".dnc",
}

_EXTENSION_TO_TYPE = {
    ".nc": "CNC",
    ".cnc": "CNC",
    ".gcode": "GCODE",
    ".iso": "ISO",
    ".prg": "PRG",
    ".txt": "TXT",
    ".min": "MIN",
    ".mpf": "MPF",
    ".eia": "EIA",
    ".tap": "TAP",
    ".ngc": "NGC",
    ".spf": "SPF",
    ".h": "H",
    ".pgm": "PGM",
    ".din": "DIN",
    ".dnc": "DNC",
    ".ptp": "PTP",
}


def _is_cnc_file(path: Path) -> bool:
    """Decide se um arquivo conta como programa CNC para a importacao.

    Vale: extensao reconhecida (`_CNC_SUFFIXES`) OU **sem extensao nenhuma**.
    Muitos controles (Fanuc/Mazak) gravam o programa so com o numero `O####`,
    sem extensao — por isso esses tambem entram. Arquivos com extensao nao-CNC
    (`.pdf`, `.png`, etc.) continuam de fora.
    """
    if not path.is_file():
        return False
    suffix = path.suffix.lower()
    return suffix == "" or suffix in _CNC_SUFFIXES


def initial_web_state() -> dict[str, Any]:
    """Estado minimo versionado que a Web UI entende."""
    from core.machine_store import list_machines, get_active_machine_id, ensure_machine_store_initialized
    from core.library_store import load_library
    from core.models_store import load_models
    import app_paths

    ensure_machine_store_initialized()
    machines = list_machines()
    active_id = get_active_machine_id()
    library = load_library(app_paths.library_path())
    saved_models = load_models(app_paths.models_path())
    
    lib_data = [
        {"find": e.find, "replace": e.replace, "label": e.label, "tags": list(e.tags)}
        for e in library
    ]

    active_command = "fanuc"
    for m in machines:
        if m.get("id") == active_id:
            active_command = m.get("command", "fanuc")
            break

    return {
        "version": 1,
        "screen": "lote",
        "folder": "",
        "importFolder": None,
        "programs": [],
        "edits": [],
        "selectedProgramIds": [],
        "summary": {
            "programsWithEdits": 0,
            "plannedEdits": 0,
            "warnings": 0,
        },
        "modal": None,
        "machines": machines,
        "activeMachineId": active_id,
        "activeMachineCommand": active_command,
        "library": lib_data,
        "savedModels": saved_models,
        "folderSync": None,
        "loadingFolder": False,
    }


def _fmt_mod(ts: float) -> str:
    """Formata mtime como 'dd/mm HH:MM' (igual ao contrato demo)."""
    return datetime.fromtimestamp(ts).strftime("%d/%m %H:%M")


def _fmt_size(num_bytes: int) -> str:
    """Formata tamanho em KB com virgula decimal (igual ao contrato demo)."""
    kb = num_bytes / 1024
    if kb < 0.1 and num_bytes > 0:
      return "0,1 KB"
    return f"{kb:.1f} KB".replace(".", ",")


def _program_from_path(path: Path) -> dict[str, Any]:
    """Monta o dict de programa esperado pela Web UI a partir de um arquivo."""
    try:
        stat = path.stat()
        mod = _fmt_mod(stat.st_mtime)
        size = _fmt_size(stat.st_size)
    except OSError:
        mod = "—"
        size = "—"
    suffix = path.suffix.lower()
    file_type = _EXTENSION_TO_TYPE.get(suffix, "NC" if suffix == "" else suffix[1:].upper())
    return {
        "id": path.name,
        "name": path.name,
        "path": str(path.parent) + "\\",
        "mod": mod,
        "size": size,
        "type": file_type,
        "chips": [],
    }


class FlowNCBridge(QObject):
    """Objeto exposto ao JavaScript via QtWebChannel.

    A bridge recebe intencoes da Web UI. Regras criticas devem permanecer em
    Python/backend; JavaScript so renderiza estado e coleta interacoes.
    """

    stateChanged = Signal(str)
    folderChanged = Signal(str, object)
    _folderLoaded = Signal(str, list, list)

    def __init__(
        self,
        state: dict[str, Any] | None = None,
        startup_flags: dict[str, Any] | None = None,
    ) -> None:
        super().__init__()
        from core.machine_store import ensure_machine_store_initialized
        ensure_machine_store_initialized()
        self._state = state or initial_web_state()
        self._startup_flags = startup_flags or {}
        # Caminhos reais por id (id == basename), fonte de verdade dos arquivos.
        self._paths: dict[str, Path] = {}
        # Candidatos da gaveta de importacao (id -> Path), antes de entrar na area.
        self._import_paths: dict[str, Path] = {}
        # Edicoes do lote: (id, Edicao). Edicao e o mesmo dominio testado do app.
        self._edits: list[tuple[str, Edicao]] = []
        self._edit_seq = 0
        # mtime_ns por id, capturado na ultima Conferencia (_scan_lote). publish()
        # usa para detectar arquivo alterado no disco entre Conferir e Publicar.
        self._scan_snapshot: dict[str, int] = {}
        # Cache de texto normalizado por id, valido enquanto o mtime_ns bater.
        # Evita reler todos os arquivos do disco a cada _rebuild_derived.
        self._text_cache: dict[str, tuple[int, str]] = {}
        # Escopo global temporario do Acesso rapido ate o bloco por maquina ficar pronto.
        self._quick_access_folders: list[str] = []
        # Monitor combinado watcher + polling para a pasta do importador.
        self._folder_monitor = FolderMonitor(self)
        self._folder_monitor.changed.connect(self._on_folder_changed)
        self._folderLoaded.connect(self._on_folder_loaded_main_thread)
        self._folder_monitor_snapshot: tuple[str, tuple[Path, ...]] | None = None
        # Report de bugs: retry periodico (10min) + gatilho no boot (contrato §16 bloco I).
        self._bug_retry_timer = QTimer(self)
        self._bug_retry_timer.timeout.connect(self._flush_bug_queue_async)
        self._bug_retry_timer.start(10 * 60 * 1000)
        self._flush_bug_queue_async()

    # ----- estado -----
    @Slot(result=str)
    def getState(self) -> str:
        return json.dumps(self._state, ensure_ascii=False)

    @Slot(result=str)
    def ping(self) -> str:
        return self._ok({"message": "FlowNCBridge ativo"})

    # ----- informacoes do app / beta -----
    @Slot(result=str)
    def getAppInfo(self) -> str:
        """Dados para o modal 'Sobre' (versao, expiracao, contato)."""
        from core.beta_guard import BETA_EXPIRY, CONTACT_EMAIL, PAGE_URL, VERSION

        return self._ok({
            "version": VERSION,
            "expiryDate": BETA_EXPIRY.isoformat(),
            "expiryFormatted": BETA_EXPIRY.strftime("%d/%m/%Y"),
            "contactEmail": CONTACT_EMAIL,
            "pageUrl": PAGE_URL,
        })

    @Slot(result=str)
    def getStartupState(self) -> str:
        """Flags de startup: aviso de expiracao e primeira execucao."""
        return self._ok(self._startup_flags)

    @Slot(result=str)
    def dismissFirstRun(self) -> str:
        """Marca a primeira execucao como vista — nao mostra mais."""
        from core.beta_guard import dismiss_first_run

        dismiss_first_run()
        self._startup_flags["first_run"] = False
        return self._ok()

    def set_state(self, state: dict[str, Any]) -> None:
        self._state = state
        self.stateChanged.emit(self.getState())

    # ----- carregamento de arquivos -----
    @Slot(result=str)
    def pickFolder(self) -> str:
        """Abre o seletor de pasta nativo e inicia o carregamento em background.

        Os arquivos NAO entram direto na area de trabalho: ficam em `importFolder`
        para o usuario escolher quais importar (ver `importPrograms`).
        """
        folder = QFileDialog.getExistingDirectory(None, "Escolher pasta de programas")
        if not folder:
            return self.getState()
        
        self._state["loadingFolder"] = True
        self._state["folder"] = folder + "\\"
        self._state["importFolder"] = {
            "path": folder + "\\",
            "programs": [],
        }
        self.stateChanged.emit(self.getState())
        
        threading.Thread(
            target=self._async_load_folder,
            args=(Path(folder),),
            daemon=True
        ).start()
        
        return self.getState()

    def _async_load_folder(self, base: Path) -> None:
        """Processa a leitura da pasta importada em background."""
        try:
            paths = sorted(p for p in base.iterdir() if _is_cnc_file(p))
            programs = [_program_from_path(p) for p in paths]
            # Emite o sinal para finalizar na thread principal
            self._folderLoaded.emit(str(base), programs, [str(p) for p in paths])
        except Exception as e:
            print(f"Erro ao ler pasta {base}: {e}")
            self._folderLoaded.emit(str(base), [], [])

    @Slot(str, list, list)
    def _on_folder_loaded_main_thread(self, base_str: str, programs: list, paths_str: list) -> None:
        """Finaliza o carregamento da pasta com segurança na thread principal (GUI)."""
        base = Path(base_str)
        paths = [Path(p) for p in paths_str]
        
        self._import_paths = {p.name: p for p in paths}
        self._state["importFolder"] = {
            "path": base_str,
            "programs": programs,
        }
        self._state["folderSync"] = self._folder_sync_payload(base, tuple(paths), pulse=False)
        self._remember_quick_access(base)
        self._folder_monitor.set_folder(base)
        
        self._state["loadingFolder"] = False
        self.stateChanged.emit(self.getState())

    @Slot(result=str)
    def addPrograms(self) -> str:
        """Abre o seletor de arquivos e adiciona programas reais ao estado."""
        filter_str = "Programas CNC (" + " ".join(
            f"*{s}" for s in sorted(_CNC_SUFFIXES)
        ) + ");;Todos os arquivos (*.*)"
        files, _ = QFileDialog.getOpenFileNames(
            None, "Adicionar programas", "", filter_str
        )
        if not files:
            return self.getState()
        existing = {p["id"] for p in self._state["programs"]}
        for f in files:
            path = Path(f)
            if path.name in existing:
                continue
            self._paths[path.name] = path
            self._state["programs"].append(_program_from_path(path))
            existing.add(path.name)
        if not self._state["folder"] and self._state["programs"]:
            self._state["folder"] = str(Path(files[0]).parent) + "\\"
        if files:
            self._remember_quick_access(Path(files[0]).parent)
        self._recompute_summary()
        return self.getState()

    @Slot(str, result=str)
    def importPrograms(self, ids_json: str) -> str:
        """Move da gaveta para a area de trabalho apenas os ids marcados.

        `ids_json` = lista JSON de ids (basenames). Ids fora de `_import_paths`
        ou ja presentes na area sao ignorados (nao duplica).
        """
        try:
            ids = json.loads(ids_json)
        except (TypeError, ValueError):
            return self._err("Lista de programas invalida")
        existing = {p["id"] for p in self._state["programs"]}
        for pid in ids:
            path = self._import_paths.get(pid)
            if path is None or pid in existing:
                continue
            self._paths[pid] = path
            self._state["programs"].append(_program_from_path(path))
            existing.add(pid)
            self._remember_quick_access(path.parent)
        self._rebuild_derived()
        return self.getState()

    @Slot(result=str)
    def getQuickAccessFolders(self) -> str:
        """Lista as pastas conhecidas do app para o menu global temporario."""
        if self._state.get("folder"):
            self._remember_quick_access(self._state["folder"])
        if self._state.get("importFolder", {}).get("path"):
            self._remember_quick_access(self._state["importFolder"]["path"])

        folders = [
            {
                "path": folder,
                "label": Path(folder.rstrip("\\/")).name or folder.rstrip("\\/"),
            }
            for folder in self._quick_access_folders[:5]
        ]
        return self._ok({"folders": folders, "scope": "global-temp"})

    @Slot(str, result=str)
    def openQuickAccessFolder(self, folder_path: str) -> str:
        """Reabre uma pasta conhecida sem passar pelo seletor nativo."""
        folder = Path(str(folder_path or "").strip())
        if not folder:
            return self._err("Pasta de acesso rápido inválida")
        if not folder.exists() or not folder.is_dir():
            return self._err("A pasta selecionada não existe mais")
        return self._load_import_folder(folder)

    @Slot(str, result=str)
    def duplicatePrograms(self, ids_json: str) -> str:
        """Duplica arquivos físicos na mesma pasta com o sufixo `_copia`."""
        try:
            ids = json.loads(ids_json)
        except (TypeError, ValueError):
            return self._err("Lista de programas inválida")

        novos: list[dict[str, Any]] = []
        for pid in ids:
            src = self._paths.get(pid)
            if src is None or not src.exists():
                return self._err(f"Programa não encontrado para duplicar: {pid}")
            dst = self._make_duplicate_path(src)
            shutil.copy2(src, dst)
            self._paths[dst.name] = dst
            novos.append(_program_from_path(dst))
            self._remember_quick_access(dst.parent)

        if novos:
            self._state["programs"].extend(novos)
        self._rebuild_derived()
        return self.getState()

    @Slot(str, result=str)
    def deleteProgramsFromDisk(self, ids_json: str) -> str:
        """Apaga do disco e remove da lista, bloqueando itens com edição pendente."""
        try:
            ids = json.loads(ids_json)
        except (TypeError, ValueError):
            return self._err("Lista de programas inválida")

        ids_set = {str(pid) for pid in ids}
        programas_com_edicao = [
            p["name"]
            for p in self._state.get("programs", [])
            if p["id"] in ids_set and p.get("chips")
        ]
        if programas_com_edicao:
            return self._err(
                "Remova ou execute as edições pendentes antes de apagar: "
                + ", ".join(programas_com_edicao)
            )

        for pid in ids:
            path = self._paths.get(pid)
            if path is not None and path.exists():
                path.unlink()
            self._paths.pop(pid, None)
            self._scan_snapshot.pop(pid, None)
            self._text_cache.pop(pid, None)

        self._state["programs"] = [
            p for p in self._state["programs"] if p["id"] not in ids_set
        ]
        self._state["selectedProgramIds"] = [
            pid for pid in self._state.get("selectedProgramIds", []) if pid not in ids_set
        ]
        self._rebuild_derived()
        return self.getState()

    @Slot(str, bool, result=str)
    def selectProgram(self, program_id: str, selected: bool) -> str:
        """Marca/desmarca um programa — dimensao selecao, so UI (ITEM-10/11).

        Responsabilidade unica: manter `selectedProgramIds`. NAO toca `self._edits`
        nem os chips — a colecao de alteracoes de cada programa independe da
        selecao (decisao do Mestre 02/07/2026). Remocao de alteracao e sempre
        explicita (`removeProgramEdit`/`removeEdit`).
        """
        sel = list(self._state.get("selectedProgramIds", []))
        if selected and program_id not in sel:
            sel.append(program_id)
            self._state["selectedProgramIds"] = sel
            self._recompute_summary()
        elif not selected and program_id in sel:
            sel.remove(program_id)
            self._state["selectedProgramIds"] = sel
            self._recompute_summary()
        return self.getState()

    @Slot(str, bool, result=str)
    def selectPrograms(self, program_ids_json: str, selected: bool) -> str:
        """Marca/desmarca múltiplos programas de uma vez (lote) para otimização."""
        import json
        try:
            ids = json.loads(program_ids_json)
        except Exception:
            return self.getState()
            
        sel = list(self._state.get("selectedProgramIds", []))
        sel_set = set(sel)
        changed = False
        if selected:
            for pid in ids:
                if pid not in sel_set:
                    sel.append(pid)
                    sel_set.add(pid)
                    changed = True
        else:
            remover = {pid for pid in ids if pid in sel_set}
            if remover:
                sel = [pid for pid in sel if pid not in remover]
                changed = True

        if changed:
            self._state["selectedProgramIds"] = sel
            self._recompute_summary()

        return self.getState()

    @Slot(result=str)
    def clearSelection(self) -> str:
        """Zera a selecao de programas (ITEM-06: reset apos Adicionar/Executar).

        Dimensao selecao apenas: NAO toca `self._edits` nem os chips.
        """
        if self._state.get("selectedProgramIds"):
            self._state["selectedProgramIds"] = []
            self._recompute_summary()
        return self.getState()

    @Slot(str, result=str)
    def removeProgram(self, program_id: str) -> str:
        """Remove um programa da area de trabalho (nao mexe no disco)."""
        self._state["programs"] = [
            p for p in self._state["programs"] if p["id"] != program_id
        ]
        self._state["selectedProgramIds"] = [
            i for i in self._state.get("selectedProgramIds", []) if i != program_id
        ]
        self._paths.pop(program_id, None)
        self._text_cache.pop(program_id, None)
        self._recompute_summary()
        return self.getState()

    # ----- contexto de maquina e snippets -----
    @Slot(result=str)
    def listMachines(self) -> str:
        from core.machine_store import list_machines
        return json.dumps(list_machines(), ensure_ascii=False)

    @Slot(str, result=str)
    def selectMachine(self, machine_id: str) -> str:
        # Se houver programas na area de trabalho ou edicoes pendentes, recusa!
        if self._state.get("programs") or self._edits:
            return self._err("Limpe as edições e programas pendentes antes de alternar o perfil de máquina.")

        from core.machine_store import set_active_machine_id, get_active_machine_id, list_machines
        from core.library_store import load_library
        from core.models_store import load_models
        import app_paths

        try:
            set_active_machine_id(machine_id)
        except Exception as exc:
            return self._err(str(exc))

        # Atualiza a maquina ativa e a biblioteca correspondente no estado
        self._state["activeMachineId"] = get_active_machine_id()
        self._state["machines"] = list_machines()

        active_command = "fanuc"
        for m in self._state["machines"]:
            if m.get("id") == self._state["activeMachineId"]:
                active_command = m.get("command", "fanuc")
                break
        self._state["activeMachineCommand"] = active_command

        library = load_library(app_paths.library_path())
        self._state["library"] = [
            {"find": e.find, "replace": e.replace, "label": e.label, "tags": list(e.tags)}
            for e in library
        ]
        self._state["savedModels"] = load_models(app_paths.models_path())

        # O callback JS deste slot ja renderiza o estado retornado — sem emit
        # para nao renderizar a tela duas vezes.
        return self.getState()

    @Slot(str, result=str)
    def createMachine(self, name: str) -> str:
        # Recusa se houver programas ou edicoes pendentes
        if self._state.get("programs") or self._edits:
            return self._err("Limpe as edições e programas pendentes antes de criar uma nova máquina.")

        from core.machine_store import create_machine, get_active_machine_id, list_machines
        from core.library_store import load_library
        from core.models_store import load_models
        import app_paths

        try:
            create_machine(name)
        except Exception as exc:
            return self._err(str(exc))

        # Atualiza a maquina ativa e a biblioteca correspondente no estado
        self._state["activeMachineId"] = get_active_machine_id()
        self._state["machines"] = list_machines()

        active_command = "fanuc"
        for m in self._state["machines"]:
            if m.get("id") == self._state["activeMachineId"]:
                active_command = m.get("command", "fanuc")
                break
        self._state["activeMachineCommand"] = active_command

        library = load_library(app_paths.library_path())
        self._state["library"] = [
            {"find": e.find, "replace": e.replace, "label": e.label, "tags": list(e.tags)}
            for e in library
        ]
        self._state["savedModels"] = load_models(app_paths.models_path())

        return self.getState()

    @Slot(str, result=str)
    def saveModels(self, models_json: str) -> str:
        """Salva a lista completa de setups de modelos da máquina ativa."""
        from core.models_store import save_models
        import app_paths
        try:
            models = json.loads(models_json)
            save_models(app_paths.models_path(), models)
            self._state["savedModels"] = models
            return self.getState()
        except Exception as exc:
            return self._err(f"Erro ao salvar modelos: {exc}")

    @Slot(str, str, result=str)
    def setMachineCommand(self, machine_id: str, command: str) -> str:
        from core.machine_store import set_machine_command, list_machines
        try:
            set_machine_command(machine_id, command)
        except Exception as exc:
            return self._err(str(exc))

        # Atualiza a lista de maquinas no estado
        self._state["machines"] = list_machines()

        # Se for o comando da maquina ativa, atualiza activeMachineCommand
        if machine_id == self._state.get("activeMachineId"):
            self._state["activeMachineCommand"] = command

        self.stateChanged.emit(self.getState())
        return self.getState()

    @Slot(str, result=str)
    def saveSnippet(self, payload_json: str) -> str:
        try:
            payload = json.loads(payload_json)
        except (TypeError, ValueError):
            return self._err("Payload de snippet invalido")

        code = str(payload.get("code", "")).strip()
        desc = str(payload.get("desc", "")).strip()
        family = str(payload.get("family", "g")).strip()
        original_code = payload.get("originalCode")

        if not code or not desc:
            return self._err("Preencha o código e a descrição")

        from core.library_store import load_library, save_library, CodeEntry
        import app_paths

        try:
            lib_path = app_paths.library_path()
            entries = load_library(lib_path)

            # Se for edicao
            if original_code:
                # Remove o antigo
                entries = [e for e in entries if e.find != original_code]

            # Remove se ja existia um com o mesmo find
            entries = [e for e in entries if e.find != code]

            # Adiciona o novo
            tag = family.upper()
            entries.append(CodeEntry(find=code, replace="", label=desc, tags=[tag]))

            save_library(lib_path, entries)

            # Recarrega a biblioteca no estado
            library = load_library(lib_path)
            self._state["library"] = [
                {"find": e.find, "replace": e.replace, "label": e.label, "tags": list(e.tags)}
                for e in library
            ]
            return self.getState()
        except Exception as exc:
            return self._err(f"Erro ao salvar snippet: {exc}")

    @Slot(str, str, result=str)
    def deleteSnippet(self, code: str, label: str) -> str:
        from core.library_store import load_library, save_library
        import app_paths

        try:
            lib_path = app_paths.library_path()
            entries = load_library(lib_path)

            # Filtra removendo o item que casa com code
            entries = [e for e in entries if e.find != code]

            save_library(lib_path, entries)

            # Recarrega a biblioteca no estado
            library = load_library(lib_path)
            self._state["library"] = [
                {"find": e.find, "replace": e.replace, "label": e.label, "tags": list(e.tags)}
                for e in library
            ]
            return self.getState()
        except Exception as exc:
            return self._err(f"Erro ao deletar snippet: {exc}")

    # ----- edicoes do lote -----
    @Slot(str, result=str)
    def createEdit(self, payload_json: str) -> str:
        """Cria uma edicao a partir do payload da Web UI e liga aos programas.

        Payload esperado: {"type":"sub|ins|ren|rem", ...campos, "targets":[ids]}.
        Validacao e dominio ficam no Python (Edicao); o JS so coleta intencao.
        """
        try:
            payload = json.loads(payload_json)
        except (TypeError, ValueError):
            return self._err("Payload de edicao invalido")
        targets = payload.get("targets") or list(self._state.get("selectedProgramIds", []))
        prog_paths = tuple(str(self._paths[i]) for i in targets if i in self._paths)
        tipo = payload.get("type")
        try:
            ed = self._build_edicao(tipo, payload, prog_paths)
        except ValueError as exc:
            return self._err(str(exc))
        self._edit_seq += 1
        new_id = f"e{self._edit_seq}"
        self._edits.append((new_id, ed))
        self._rebuild_derived()
        # ITEM-06: expoe o id da leva recem-criada para o "Desfazer" do front
        # remover exatamente esta leva (removeEdit), sem tocar nas anteriores.
        st = json.loads(self.getState())
        st["lastCreatedEditId"] = new_id
        return json.dumps(st, ensure_ascii=False)

    @Slot(str, result=str)
    def removeEdit(self, edit_id: str) -> str:
        """Remove uma edicao do lote pelo id (todos os programas)."""
        self._edits = [(i, e) for (i, e) in self._edits if i != edit_id]
        self._rebuild_derived()
        return self.getState()

    @Slot(str, str, result=str)
    def removeProgramEdit(self, program_id: str, edit_id: str) -> str:
        """Remove a edicao de UM programa (semantica do chip na linha).

        Se o programa era o unico no escopo da edicao, a edicao inteira sai.
        """
        novo: list[tuple[str, Edicao]] = []
        for eid, ed in self._edits:
            if eid == edit_id and ed.programas:
                restante = tuple(p for p in ed.programas if Path(p).name != program_id)
                if not restante:
                    continue  # escopo esvaziou: descarta a edicao
                ed = replace(ed, programas=restante)
            novo.append((eid, ed))
        self._edits = novo
        self._rebuild_derived()
        return self.getState()

    @Slot(str, str, str, result=str)
    def updateProgramEdit(self, program_id: str, edit_id: str, payload_json: str) -> str:
        """Confirma a correcao de uma chip (fluxo Salvar alteracoes / F2).

        Troca a edicao antiga pela corrigida no mesmo lugar da lista, para nao
        reordenar os chips do programa: se `program_id` era o unico no escopo
        de `edit_id`, a nova edicao substitui a antiga no proprio indice; se a
        edicao era compartilhada com outros programas, so a fatia deste
        programa sai (como `removeProgramEdit`) e a nova entra logo em
        seguida, sem mexer na posicao dos demais.
        """
        try:
            payload = json.loads(payload_json)
        except (TypeError, ValueError):
            return self._err("Payload de edicao invalido")
        idx = next((i for i, (eid, _e) in enumerate(self._edits) if eid == edit_id), None)
        if idx is None:
            return self._err("Alteração original não encontrada")
        targets = payload.get("targets") or [program_id]
        prog_paths = tuple(str(self._paths[i]) for i in targets if i in self._paths)
        if not prog_paths:
            return self._err("Marque ao menos um programa")
        tipo = payload.get("type")
        try:
            new_ed = self._build_edicao(tipo, payload, prog_paths)
        except ValueError as exc:
            return self._err(str(exc))

        _old_eid, old_ed = self._edits[idx]
        restante = tuple(p for p in old_ed.programas if Path(p).name != program_id) if old_ed.programas else ()
        self._edit_seq += 1
        new_id = f"e{self._edit_seq}"
        if restante:
            self._edits[idx] = (_old_eid, replace(old_ed, programas=restante))
            self._edits.insert(idx + 1, (new_id, new_ed))
        else:
            self._edits[idx] = (new_id, new_ed)
        self._rebuild_derived()
        st = json.loads(self.getState())
        st["lastCreatedEditId"] = new_id
        return json.dumps(st, ensure_ascii=False)

    def _build_edicao(self, tipo: str, p: dict[str, Any], paths: tuple[str, ...]) -> Edicao:
        if tipo == "sub":
            origem = (p.get("from") or "").strip()
            destino = (p.get("to") or "").strip()
            if not origem or not destino:
                raise ValueError("Preencha o codigo de origem e o de destino")
            return Edicao(tipo="swap", origem=origem, destino=destino, programas=paths)
        if tipo == "rem":
            origem = (p.get("code") or "").strip()
            if not origem:
                raise ValueError("Preencha o codigo a remover")
            return Edicao(tipo="swap", origem=origem, destino="", remover=True, programas=paths)
        if tipo == "ins":
            bloco = (p.get("block") or "").strip()
            if not bloco:
                raise ValueError("Preencha o bloco a inserir")
            pos = p.get("pos") or "start"
            if pos == "after":
                ancora = (p.get("anchor") or "").strip()
                if not ancora:
                    raise ValueError("Preencha o código âncora para a inserção")
                return Edicao(tipo="ins", texto=bloco, modo="code", codigo=ancora, programas=paths)
            return Edicao(tipo="ins", texto=bloco, modo="line", linha=0 if pos == "start" else 10**9, programas=paths)
        if tipo == "ren":
            prefix = (p.get("prefix") or "").strip()
            if not prefix:
                raise ValueError("Preencha o prefixo do novo nome")
            num = int(p.get("num") or 1)
            novo = f"{prefix}{str(num).zfill(3)}"
            erro = nome_invalido(novo)  # mesma regra do core/rename_file
            if erro:
                raise ValueError(erro)
            return Edicao(tipo="rename", novo_nome=novo, programas=paths[:1])
        raise ValueError(f"Tipo de edicao desconhecido: {tipo!r}")

    # ----- editor por arquivo -----
    @Slot(str, result=str)
    def openEditor(self, program_id: str) -> str:
        """Le o conteudo real do programa para o editor lateral."""
        path = self._paths.get(program_id)
        if path is None:
            return self._err("Programa nao encontrado")
        try:
            texto, _info = read_file(path)
        except Exception as exc:  # noqa: BLE001 — nunca silenciar falha de leitura
            return self._err(f"Nao foi possivel ler {path.name}: {exc}")
        editor_text = texto.replace("\r\n", "\n").replace("\r", "\n")
        return self._ok({"programId": program_id, "content": editor_text})

    @Slot(str, str, result=str)
    def saveEditor(self, program_id: str, content: str) -> str:
        """Grava o conteudo do editor pelo fluxo in-place existente (atomico+SHA)."""
        path = self._paths.get(program_id)
        if path is None:
            return self._err("Programa nao encontrado")
        try:
            _texto, info = read_file(path)
        except Exception as exc:  # noqa: BLE001
            return self._err(f"Nao foi possivel ler {path.name}: {exc}")
        out = content if info.eol == "\n" else content.replace("\n", info.eol)
        res = salvar_no_lugar(path, out, info)
        if not res.ok:
            return self._err(f"{path.name}: {res.mensagem}")

        # Atualiza os metadados do programa correspondente no estado interno
        for p in self._state["programs"]:
            if p["id"] == program_id:
                fresh = _program_from_path(path)
                p["mod"], p["size"] = fresh["mod"], fresh["size"]
                break

        self.stateChanged.emit(self.getState())

        return json.dumps({
            "ok": True,
            "saved": True,
            "data": {
                "programId": program_id,
                "saved": True
            }
        }, ensure_ascii=False)

    # ----- conferir / publicar -----
    @Slot(result=str)
    def runCheck(self, _payload_json: str = "") -> str:
        """Conferencia: mesma cadeia logica da publicacao, sem gravar nada."""
        scan = self._scan_lote()
        modal = {
            "kind": "conferir",
            "programasAfetados": scan.programas_afetados(),
            "totalTrocas": scan.total_trocas,
            "totalRenomeacoes": scan.total_renomeacoes,
            "programasComBloco": scan.programas_com_bloco,
            "conflitoRename": scan.tem_conflito_rename,
            "semEfeito": [
                f"{e.tipo}:{e.origem or e.texto or e.novo_nome}" for e in scan.sem_efeito()
            ],
        }
        self._state["modal"] = modal
        return self.getState()

    @Slot(result=str)
    def publish(self) -> str:
        """Publica de verdade: gravacao in-place atomica + renomeacao em 2 fases."""
        bloqueio = self._bloqueio_execucao()
        if bloqueio:
            return self._err(bloqueio)
        erros: list[str] = []
        gravados = 0
        edicoes = [e for (_i, e) in self._edits]
        quando = datetime.now().strftime("%d/%m %H:%M")
        prog_por_id = {p["id"]: p for p in self._state["programs"]}
        escopos = self._escopos_das_edicoes(edicoes)
        for program_id, path in list(self._paths.items()):
            prog = prog_por_id.get(program_id)
            if prog is None:
                continue
            # Nenhuma edicao toca este programa: nao le nem grava nada.
            if not any(esc is None or program_id in esc for esc in escopos):
                continue
            snapshot_ns = self._scan_snapshot.get(program_id)
            if snapshot_ns is not None:
                try:
                    atual_ns = path.stat().st_mtime_ns
                except OSError:
                    atual_ns = None
                if atual_ns != snapshot_ns:
                    erros.append(
                        f"{path.name}: arquivo mudou desde a ultima conferencia "
                        "— refaca 'Conferir' antes de publicar"
                    )
                    continue
            try:
                texto, info = read_file(path)
            except Exception as exc:  # noqa: BLE001
                erros.append(f"{path.name}: nao foi possivel ler ({exc})")
                continue
            editor_text = texto.replace("\r\n", "\n").replace("\r", "\n")
            final, _ns, _ni = aplicar_edicoes_no_programa(editor_text, edicoes, path.name)
            if final == editor_text:
                continue
            out = final if info.eol == "\n" else final.replace("\n", info.eol)
            res = salvar_no_lugar(path, out, info)
            if res.ok:
                gravados += 1
                prog["execucao"] = self._resultado_execucao(prog, quando)
            else:
                erros.append(f"{path.name}: {res.mensagem}")
        renomeados = self._aplicar_renomeacoes(edicoes, erros)
        self._state["modal"] = {
            "kind": "resultado",
            "gravados": gravados,
            "renomeados": renomeados,
            "erros": erros,
            "ok": not erros,
        }
        # Apos publicar, recarrega metadados (mtime/size mudaram no disco).
        for p in self._state["programs"]:
            real = self._paths.get(p["id"])
            if real is not None and real.exists():
                fresh = _program_from_path(real)
                p["mod"], p["size"] = fresh["mod"], fresh["size"]

        if not erros:
            self._reset_edits()
        else:
            self._rebuild_derived()

        return self.getState()

    def _reset_edits(self) -> None:
        """Limpa todas as edicoes planejadas e atualiza o estado derivado."""
        self._edits = []
        self._edit_seq = 0
        self._rebuild_derived()

    @Slot(result=str)
    def clearEdits(self) -> str:
        """Limpa manualmente todas as edicoes do lote."""
        self._reset_edits()
        return self.getState()

    @Slot(str, result=str)
    def runVerify(self, codes_json: str = "") -> str:
        """Verificador em Lote: presenca real de cada codigo por programa.

        `codes_json` = lista de codigos a verificar. Vazio -> deriva dos codigos
        das edicoes atuais; sem edicoes, usa um conjunto padrao comum.
        """
        codes: list[str] = []
        try:
            parsed = json.loads(codes_json) if codes_json else []
            codes = [str(c).strip() for c in parsed if str(c).strip()]
        except (TypeError, ValueError):
            codes = []
        if not codes:
            codes = self._codes_das_edicoes() or ["G54", "M08", "G41", "T01"]

        rows: list[dict[str, Any]] = []
        for p in self._state["programs"]:
            path = self._paths.get(p["id"])
            if path is None:
                continue
            res = self._texto_cacheado(p["id"], path)
            if res is None:
                continue
            counts = [
                len(find_spans(res[1], c, Mode.AUTO, case_sensitive=True)) for c in codes
            ]
            rows.append({"program": p["name"], "counts": counts})

        self._state["verify"] = {"codes": codes, "rows": rows}
        self._state["screen"] = "verify"
        return self.getState()

    def _codes_das_edicoes(self) -> list[str]:
        """Codigos referenciados pelas edicoes (origem de swap; ancora de ins)."""
        vistos: list[str] = []
        for _eid, ed in self._edits:
            cod = ed.origem if ed.tipo == "swap" else (ed.codigo or "")
            cod = cod.strip()
            if cod and cod not in vistos:
                vistos.append(cod)
        return vistos

    @Slot(result=str)
    def getFanucManual(self) -> str:
        """Manual Fanuc (Biblioteca de Consulta) — markdown para superficie read-only.

        Separado da biblioteca operacional de snippets (library_store); nenhuma
        edicao passa por aqui. Fonte empacotada junto com o contrato HTML.
        """
        import sys

        meipass = getattr(sys, "_MEIPASS", None)
        root = Path(meipass) if meipass else Path(__file__).resolve().parents[2]
        path = root / "docs" / "PLANEJAMENTO" / "manuais" / "Manual_Programacao_Fanuc_CNC.md"
        try:
            return json.dumps({"ok": True, "markdown": path.read_text(encoding="utf-8")})
        except OSError as exc:
            return json.dumps({"ok": False, "error": f"Manual indisponivel: {exc}"})

    @Slot(str, str, result=str)
    def reportBug(self, descricao: str, tela: str) -> str:
        """Grava o reporte na fila local e dispara envio em segundo plano.

        Offline-first (contrato §16 bloco I): o modal ve sucesso na hora,
        mesmo sem internet — o envio real acontece em background e nunca
        bloqueia esta chamada.
        """
        from app_paths import bug_queue_path
        from core.beta_guard import VERSION
        from core.bug_report import add_report

        descricao = descricao.strip()
        if not descricao:
            return self._err("Descreva o problema antes de enviar")

        machines = self._state.get("machines", [])
        active_id = self._state.get("activeMachineId", "")
        maquina_ativa = next(
            (m.get("name", "") for m in machines if m.get("id") == active_id), "",
        )
        add_report(
            bug_queue_path(),
            descricao=descricao,
            versao=VERSION,
            maquina_ativa=maquina_ativa,
            tela=tela.strip(),
        )
        self._flush_bug_queue_async()
        return self._ok()

    @Slot(result=str)
    def retryBugQueue(self) -> str:
        """Gatilho manual de retry (chamado pelo JS ao detectar volta de rede)."""
        self._flush_bug_queue_async()
        return self._ok()

    def _flush_bug_queue_async(self) -> None:
        from app_paths import bug_queue_path
        from core.bug_report import flush_queue

        threading.Thread(
            target=flush_queue, args=(bug_queue_path(),), daemon=True,
        ).start()

    @Slot(result=str)
    def undoLastSave(self) -> str:
        """Desfazer a ultima gravacao — backend atual nao expoe undo seguro."""
        return self._err("Desfazer ainda nao esta disponivel neste fluxo")

    def _aplicar_renomeacoes(self, edicoes: list[Edicao], erros: list[str]) -> int:
        rens = [
            (Path(ed.programas[0]), ed.novo_nome)
            for ed in edicoes
            if ed.tipo == "rename" and ed.programas
        ]
        if not rens:
            return 0
        renomeados = 0
        for (origem, _), res in zip(rens, renomear_em_duas_fases(rens)):
            if not res.ok:
                erros.append(f"{origem.name}: {res.mensagem}")
            elif res.novo_path is not None and res.novo_path.name != origem.name:
                renomeados += 1
                origem_name = origem.name
                novo_name = res.novo_path.name
                # mantem o mapa de paths coerente com o novo nome no disco
                self._paths.pop(origem_name, None)
                self._paths[novo_name] = res.novo_path
                self._text_cache.pop(origem_name, None)
                
                # Atualiza o id/name do programa correspondente no estado
                for p in self._state["programs"]:
                    if p["id"] == origem_name:
                        p["id"] = novo_name
                        p["name"] = novo_name
                        break
                        
                # Atualiza também a lista de selecionados se necessário
                sel = self._state.get("selectedProgramIds", [])
                if origem_name in sel:
                    sel = [novo_name if x == origem_name else x for x in sel]
                    self._state["selectedProgramIds"] = sel
        return renomeados

    def _load_import_folder(self, base: Path) -> str:
        """Carrega uma pasta conhecida na gaveta de importação."""
        paths = sorted(p for p in base.iterdir() if _is_cnc_file(p))
        self._import_paths = {p.name: p for p in paths}
        self._state["folder"] = str(base) + "\\"
        self._state["importFolder"] = {
            "path": str(base) + "\\",
            "programs": [_program_from_path(p) for p in paths],
        }
        self._state["folderSync"] = self._folder_sync_payload(base, tuple(paths), pulse=False)
        self._remember_quick_access(base)
        self._folder_monitor.set_folder(base)
        return self.getState()

    def _on_folder_changed(self, folder_path: str, files: object) -> None:
        """Ponte de sinal para a etapa D2.

        O monitor ja detecta a mudanca de conteudo; nesta etapa a bridge so
        registra o ultimo snapshot e reexpõe o evento para quem quiser assinar.
        """
        normalized_files: tuple[Path, ...]
        if isinstance(files, tuple):
            normalized_files = files
        else:
            normalized_files = tuple(files or ())
        self._folder_monitor_snapshot = (folder_path, normalized_files)
        base = Path(str(folder_path).rstrip("\\/"))
        self._import_paths = {p.name: p for p in normalized_files}
        self._state["folder"] = str(base) + "\\"
        self._state["importFolder"] = {
            "path": str(base) + "\\",
            "programs": [_program_from_path(p) for p in normalized_files],
        }
        self._state["folderSync"] = self._folder_sync_payload(base, normalized_files, pulse=True)
        for prog in self._state.get("programs", []):
            path = self._paths.get(prog["id"])
            if path is None or not path.exists() or path.parent != base:
                continue
            fresh = _program_from_path(path)
            prog["mod"] = fresh["mod"]
            prog["size"] = fresh["size"]
            prog["type"] = fresh["type"]
        self.folderChanged.emit(folder_path, normalized_files)
        self.stateChanged.emit(self.getState())

    def _folder_sync_payload(
        self,
        base: Path,
        files: tuple[Path, ...],
        *,
        pulse: bool,
    ) -> dict[str, Any]:
        """Resumo compacto da sincronizacao da pasta ativa para a Web UI."""
        checked_at = datetime.now().strftime("%H:%M:%S")
        count = len(files)
        if count == 0:
            message = f"Pasta vazia · {checked_at}"
            kind = "empty"
        else:
            message = f"{count} programa{'s' if count != 1 else ''} · {checked_at}"
            kind = "ready"
        return {
            "path": str(base) + "\\",
            "count": count,
            "checkedAt": checked_at,
            "message": message,
            "kind": kind,
            "pulse": pulse,
        }

    def _remember_quick_access(self, folder: str | Path | None) -> None:
        """Mantém as últimas pastas abertas em memória, por sessão."""
        if folder is None:
            return
        raw = str(folder).strip()
        if not raw:
            return
        normalized = str(Path(raw.rstrip("\\/")).resolve()) + "\\"
        self._quick_access_folders = [
            item for item in self._quick_access_folders if item != normalized
        ]
        self._quick_access_folders.insert(0, normalized)
        del self._quick_access_folders[5:]

    @staticmethod
    def _make_duplicate_path(src: Path) -> Path:
        """Gera `arquivo_copia.ext`, `arquivo_copia2.ext`, ... na mesma pasta."""
        stem = src.stem
        suffix = src.suffix
        parent = src.parent
        first = parent / f"{stem}_copia{suffix}"
        if not first.exists():
            return first
        idx = 2
        while True:
            candidate = parent / f"{stem}_copia{idx}{suffix}"
            if not candidate.exists():
                return candidate
            idx += 1

    @staticmethod
    def _escopos_das_edicoes(edicoes: list[Edicao]) -> list[set[str] | None]:
        """Conjunto de nomes por edicao, calculado UMA vez (None = todos).

        Substitui chamadas repetidas a `no_escopo`, que reconstruia o set a
        cada programa x edicao.
        """
        return [
            {Path(p).name for p in ed.programas} if ed.programas else None
            for ed in edicoes
        ]

    def _texto_cacheado(self, name: str, path: Path) -> tuple[int | None, str] | None:
        """Texto normalizado do programa, com cache por mtime_ns.

        Devolve (mtime_ns, texto) ou None se o arquivo estiver ilegivel. So vai
        ao disco quando o mtime mudou desde a ultima leitura.
        """
        try:
            mtime_ns: int | None = path.stat().st_mtime_ns
        except OSError:
            mtime_ns = None
        cached = self._text_cache.get(name) if mtime_ns is not None else None
        if cached is not None and cached[0] == mtime_ns:
            return mtime_ns, cached[1]
        try:
            texto, _info = read_file(path)
        except Exception:  # noqa: BLE001 — programa ilegivel sai da analise
            return None
        texto_norm = texto.replace("\r\n", "\n").replace("\r", "\n")
        if mtime_ns is not None:
            self._text_cache[name] = (mtime_ns, texto_norm)
        return mtime_ns, texto_norm

    def _scan_lote(self) -> Any:
        programas: dict[str, str] = {}
        edicoes = [e for (_i, e) in self._edits]
        self._scan_snapshot = {}
        if not edicoes:
            return scan_lote([], {})

        escopos = self._escopos_das_edicoes(edicoes)
        for p in self._state["programs"]:
            name = p["id"]
            # Apenas lê e analisa se o programa estiver no escopo de alguma edição planejada
            if not any(esc is None or name in esc for esc in escopos):
                continue

            path = self._paths.get(name)
            if path is None:
                continue
            res = self._texto_cacheado(name, path)
            if res is None:
                continue
            mtime_ns, texto_norm = res
            if mtime_ns is not None:
                self._scan_snapshot[name] = mtime_ns
            programas[path.name] = texto_norm
        return scan_lote(edicoes, programas)

    def _rebuild_derived(self) -> None:
        """Reconstroi chips por programa e o espelho de edicoes a partir do scan."""
        scan = self._scan_lote()
        # n por (indice da edicao, nome do programa)
        n_lookup: dict[tuple[int, str], int] = {}
        for idx, res in enumerate(scan.resultados):
            for pp in res.por_programa:
                n_lookup[(idx, pp.nome)] = pp.n
        ren_por_origem = {Path(r.path).name: r for r in track_renomeacoes(
            [e for (_i, e) in self._edits])}
        escopos = self._escopos_das_edicoes([e for (_i, e) in self._edits])

        for p in self._state["programs"]:
            chips: list[dict[str, Any]] = []
            name = p["id"]
            # Programa ja executado nesta sessao? (execucao gravada por publish)
            executado = bool(p.get("execucao"))
            for idx, (eid, ed) in enumerate(self._edits):
                esc = escopos[idx]
                if esc is not None and name not in esc:
                    continue
                n = n_lookup.get((idx, name), 0)
                if ed.tipo == "swap":
                    status = self._status_por_ocorrencia(n, executado)
                    chips.append(self._com_status({
                        "editId": eid,
                        "type": "rem" if not ed.destino else "sub",
                        "from": ed.origem,
                        "to": ed.destino or "(remover)",
                        "code": ed.origem,
                        "conflictMsg": f"{ed.origem} nao encontrado em {name}" if n == 0 else "",
                    }, status))
                elif ed.tipo == "ins":
                    status = self._status_por_ocorrencia(n, executado)
                    chips.append(self._com_status({
                        "editId": eid,
                        "type": "ins",
                        "block": ed.texto,
                        "pos": "after" if ed.modo == "code" else ("start" if ed.linha == 0 else "end"),
                        "anchor": ed.codigo if ed.modo == "code" else "",
                    }, status))
                elif ed.tipo == "rename":
                    r = ren_por_origem.get(name)
                    if r and (r.duplicado or r.colide_disco):
                        status = StatusAlteracao.CONFLITO
                    else:
                        status = StatusAlteracao.APLICADA if executado else StatusAlteracao.PENDENTE
                    chips.append(self._com_status({
                        "editId": eid,
                        "type": "ren",
                        "prefix": ed.novo_nome,
                        "newName": r.novo if r else ed.novo_nome,
                    }, status))
            p["chips"] = chips

        nomes_programas = {p["id"] for p in self._state["programs"]}
        edits_estado: list[dict[str, Any]] = []
        for idx, (eid, ed) in enumerate(self._edits):
            esc = escopos[idx]
            alcancados = nomes_programas if esc is None else esc & nomes_programas
            status = StatusAlteracao.PENDENTE if alcancados else StatusAlteracao.ORFA
            edits_estado.append({
                "id": eid,
                "type": ed.tipo,
                "label": self._edit_label(ed),
                "status": status.value,
            })
        self._state["edits"] = edits_estado
        self._recompute_summary()

    @staticmethod
    def _resultado_execucao(prog: dict[str, Any], quando: str) -> dict[str, Any]:
        """Resultado de execucao por programa: aplicadas / total / quando.

        `total` = alteracoes no escopo do programa; `aplicadas` = as que tinham
        onde agir (exclui nao_encontrada/conflito/orfa). Derivado dos chips atuais.
        """
        chips = prog.get("chips", [])
        total = len(chips)
        aplicadas = sum(
            1 for c in chips
            if c.get("status") not in (
                StatusAlteracao.NAO_ENCONTRADA.value,
                StatusAlteracao.CONFLITO.value,
                StatusAlteracao.ORFA.value,
            )
        )
        return {"aplicadas": aplicadas, "total": total, "quando": quando}

    def _bloqueio_execucao(self) -> str:
        """Mensagem de bloqueio se houver alteracao em conflito/orfa; senao ''."""
        for e in self._state.get("edits", []):
            if e.get("status") == StatusAlteracao.ORFA.value:
                return "Ha alteracao sem programa marcado — marque um programa ou remova a alteracao."
        for p in self._state.get("programs", []):
            for c in p.get("chips", []):
                if c.get("status") == StatusAlteracao.CONFLITO.value:
                    return "Ha conflito entre alteracoes — resolva antes de executar."
        return ""

    @staticmethod
    def _status_por_ocorrencia(n: int, executado: bool) -> StatusAlteracao:
        """Situacao de um chip swap/ins a partir da contagem de ocorrencias.

        n==0 -> nao encontrada (publica, 0 ocorrencia). Caso contrario, aplicada
        se o programa ja foi executado nesta sessao, senao pendente.
        """
        if n == 0:
            return StatusAlteracao.NAO_ENCONTRADA
        return StatusAlteracao.APLICADA if executado else StatusAlteracao.PENDENTE

    @staticmethod
    def _com_status(chip: dict[str, Any], status: StatusAlteracao) -> dict[str, Any]:
        """Anexa `status` e o `conflict` legado derivado (retrocompat do render)."""
        chip["status"] = status.value
        chip["conflict"] = status.conflict_legado
        return chip

    @staticmethod
    def _edit_label(ed: Edicao) -> str:
        if ed.tipo == "swap":
            return f"Remover {ed.origem}" if not ed.destino else f"{ed.origem}→{ed.destino}"
        if ed.tipo == "ins":
            pos_label = f"após {ed.codigo}" if ed.modo == "code" else ("no início" if ed.linha == 0 else "no final")
            return f"Inserir {ed.texto} {pos_label}"
        if ed.tipo == "rename":
            return f"Renomear {ed.novo_nome}"
        return ed.tipo

    # ----- helpers internos -----
    def _recompute_summary(self) -> None:
        programs = self._state.get("programs", [])
        with_edits = sum(1 for p in programs if p.get("chips"))
        planned = sum(len(p.get("chips", [])) for p in programs)
        warnings = sum(
            1 for p in programs for c in p.get("chips", []) if c.get("conflict")
        )
        self._state["summary"] = {
            "programsWithEdits": with_edits,
            "plannedEdits": planned,
            "warnings": warnings,
        }

    @staticmethod
    def _ok(data: dict[str, Any] | None = None) -> str:
        return json.dumps({"ok": True, "data": data or {}}, ensure_ascii=False)

    @staticmethod
    def _err(message: str) -> str:
        return json.dumps({"ok": False, "error": message}, ensure_ascii=False)
