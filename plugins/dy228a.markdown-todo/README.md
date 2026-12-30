# Markdown Todo

Manage todo lists inside Markdown files with ease. A Winc declarative plugin ported from [fabiospampinato/vscode-markdown-todo](https://github.com/fabiospampinato/vscode-markdown-todo) v2.0.2.

## Requirements

- Winc >= 0.4.0
- Python 3 on the `PATH` (`python3` on Linux/macOS, `python` on Windows)

## Install

In Winc, open **Settings → Plugins → Add Plugin → Load Development Plugin** and choose this folder, or build a ZIP with:

```sh
winc plugin pack .
```

## Usage

Four commands are available in the command palette when editing a Markdown document:

| Command | Description |
| --- | --- |
| `Markdown Todo: Toggle Todo` | Toggle a todo |
| `Markdown Todo: Toggle Done` | Toggle a todo as done |
| `Markdown Todo: Decrease` | Decrease the "todo-ness" of a line: checked → unchecked → list → plain line |
| `Markdown Todo: Increase` | Increase the "todo-ness" of a line: plain line → list → unchecked → checked |

All selected lines are transformed at once; with no selection, the line at the caret is used. The line-matching rules and replacement order are ported verbatim from the original VS Code extension v2.0.2, so behavior is identical.

### Keybindings (Markdown files)

| Shortcut | Command |
| --- | --- |
| `Ctrl+Enter` (Windows/Linux), `Cmd+Enter` (macOS), `Alt+Enter` | Toggle Todo |
| `Alt+D` | Toggle Done |

## Settings

| Key | Options | Default | Description |
| --- | --- | --- | --- |
| `symbols.bullet` | `-`, `*`, `+` | `-` | Todo bullet symbol |
| `symbols.done` | `x`, `X` | `x` | Todo done symbol |

## Development

```sh
winc plugin check .
winc plugin pack .
```

## License

MIT © Fabio Spampinato (original extension) and Winc Markdown Todo port contributors.
