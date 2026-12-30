# Markdown Todo

轻松管理 Markdown 文件中的待办清单。本插件移植自 [fabiospampinato/vscode-markdown-todo](https://github.com/fabiospampinato/vscode-markdown-todo) v2.0.2，适用于 Winc 编辑器。

## 依赖

- Winc >= 0.4.0
- `PATH` 中可找到 Python 3（Linux/macOS 为 `python3`，Windows 为 `python`）

## 安装

在 Winc 中打开「设置 → 插件 → 添加插件 → 加载开发插件」并选择本目录；也可以先打包再安装：

```sh
winc plugin pack .
```

## 用法

编辑 Markdown 文件时，命令面板中提供 4 个命令：

| 命令 | 说明 |
| --- | --- |
| `Markdown Todo: 切换待办` | 切换待办状态 |
| `Markdown Todo: 切换完成状态` | 将待办标记为已完成 / 取消完成 |
| `Markdown Todo: 降低待办等级` | 已勾选 → 未勾选 → 列表项 → 普通行 |
| `Markdown Todo: 提高待办等级` | 普通行 → 列表项 → 未勾选 → 已勾选 |

支持同时转换选中的多行；未选中文本时作用于光标所在行。

### 快捷键（仅 Markdown 文件）

| 快捷键 | 命令 |
| --- | --- |
| `Ctrl+Enter`（Windows/Linux）、`Cmd+Enter`（macOS）、`Alt+Enter` | 切换待办 |
| `Alt+D` | 切换完成状态 |

## 设置

| 键 | 可选项 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `symbols.bullet` | `-`、`*`、`+` | `-` | 待办列表符号 |
| `symbols.done` | `x`、`X` | `x` | 已完成标记符号 |

## 开发

```sh
winc plugin check .
winc plugin pack .
```

## 许可证

MIT © Fabio Spampinato（原 VSCode 扩展）及本移植项目贡献者。
