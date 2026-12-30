# Changelog

## 1.0.1

- Fix: keep the last (empty) line so the caret on an empty file or the empty trailing line can be toggled when adding the next todo.
- Fix: require whitespace after a bullet so text like `**Important** buy milk` keeps its leading `*`.
- Fix: use `python` on Windows (where `python.org` installs `python.exe` rather than `python3.exe`) and `python3` elsewhere.

## 1.0.0

- Initial Winc port of `fabiospampinato/vscode-markdown-todo` v2.0.2.
- Four commands: Toggle Todo, Toggle Done, Decrease, Increase.
- Keybindings: Ctrl/Cmd+Enter, Alt+Enter, Alt+D in Markdown files.
- Configurable bullet (`-`, `*`, `+`) and done (`x`, `X`) symbols.
