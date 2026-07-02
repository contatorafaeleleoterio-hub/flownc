import { EditorView, basicSetup } from "codemirror"
import { EditorState, Compartment } from "@codemirror/state"
import { keymap } from "@codemirror/view"
import { StreamLanguage } from "@codemirror/language"
import { undo, redo } from "@codemirror/commands"

// Expõe na window para acesso direto do front-end
window.CodeMirror = {
  EditorView,
  EditorState,
  Compartment,
  basicSetup,
  keymap,
  StreamLanguage,
  undo,
  redo
};
