import { EditorView, basicSetup } from "codemirror"
import { EditorState, Compartment } from "@codemirror/state"
import { keymap } from "@codemirror/view"
import { StreamLanguage, HighlightStyle, syntaxHighlighting } from "@codemirror/language"
import { undo, redo } from "@codemirror/commands"
import { tags, Tag } from "@lezer/highlight"

// Expõe na window para acesso direto do front-end
window.CodeMirror = {
  EditorView,
  EditorState,
  Compartment,
  basicSetup,
  keymap,
  StreamLanguage,
  HighlightStyle,
  syntaxHighlighting,
  tags,
  Tag,
  undo,
  redo
};
