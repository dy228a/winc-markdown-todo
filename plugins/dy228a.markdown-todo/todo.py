#!/usr/bin/env python3
"""Line transformations for the Winc Markdown Todo plugin.

Ported from fabiospampinato/vscode-markdown-todo (v2.0.2, MIT).
Reads the whole document from stdin and writes the transformed document to stdout.
Only lines in the given 1-based, inclusive selection range are touched.
"""

import re
import sys


# A bullet is only recognized when followed by whitespace, so text like
# "**Important** buy milk" keeps its leading asterisk as content.
LINE_RE = re.compile(r"^(\s*)(?:([*+-])(\s+))?(.*)$")
LIST_RE = re.compile(r"^(\s*)([*+-])(\s+)(.*)$")
TODO_BOX_RE = re.compile(r"^(\s*)([*+-])(\s+\[ \]\s*)(.*)$")
TODO_DONE_RE = re.compile(r"^(\s*)([*+-])(\s+\[[xX]\]\s*)(.*)$")


def make_rules(command, bullet, done):
    """Return the ordered [regex, replacement] rules for one command."""
    if command == "toggle-done":
        return [
            (TODO_DONE_RE, lambda m: f"{m[1]}{m[2]} [ ] {m[4]}"),
            (TODO_BOX_RE, lambda m: f"{m[1]}{m[2]} [{done}] {m[4]}"),
            (LINE_RE, lambda m: f"{m[1]}{bullet} [{done}] {m[4]}"),
        ]

    if command == "toggle-todo":
        return [
            (TODO_BOX_RE, lambda m: f"{m[1]}{m[4]}"),
            (TODO_DONE_RE, lambda m: f"{m[1]}{m[2]} [ ] {m[4]}"),
            (LINE_RE, lambda m: f"{m[1]}{bullet} [ ] {m[4]}"),
        ]

    if command == "decrease":
        return [
            (TODO_DONE_RE, lambda m: f"{m[1]}{m[2]} [ ] {m[4]}"),
            (TODO_BOX_RE, lambda m: f"{m[1]}{m[2]} {m[4]}"),
            (LIST_RE, lambda m: f"{m[1]}{m[4]}"),
        ]

    if command == "increase":
        return [
            # An already checked todo stays as it is (the first matching rule wins).
            (TODO_DONE_RE, lambda m: m[0]),
            (TODO_BOX_RE, lambda m: f"{m[1]}{m[2]} [{done}] {m[4]}"),
            (LIST_RE, lambda m: f"{m[1]}{bullet} [ ] {m[4]}"),
            (LINE_RE, lambda m: f"{m[1]}{bullet} {m[4]}"),
        ]

    raise ValueError(f"Unknown command: {command}")


def split_lines(text):
    """Split into lines while preserving LF / CRLF endings, without treating other Unicode separators as newlines."""
    parts = text.split("\n")
    lines = [part + "\n" for part in parts[:-1]]
    # Always keep the final part, even when empty: it represents the last line
    # (e.g. an empty file, or the empty line after a trailing newline) where the
    # caret commonly sits when adding the next todo.
    lines.append(parts[-1])
    return lines


def transform(text, command, bullet, done, start_line, end_line):
    """Apply the first matching rule to every selected line, leaving other lines untouched."""
    lines = split_lines(text)
    rules = make_rules(command, bullet, done)

    first = max(1, min(start_line, end_line))
    last = min(len(lines), max(start_line, end_line))

    for line_nr in range(first, last + 1):
        index = line_nr - 1
        line = lines[index].rstrip("\r\n")
        ending = lines[index][len(line):]

        for regex, replacement in rules:
            if regex.search(line):
                lines[index] = regex.sub(replacement, line, count=1) + ending
                break

    return "".join(lines)


def main():
    if len(sys.argv) != 6:
        print("usage: todo.py <command> <bullet> <done> <startLine> <endLine>", file=sys.stderr)
        sys.exit(1)

    command = sys.argv[1]
    bullet = sys.argv[2] if sys.argv[2] in ("-", "*", "+") else "-"
    done = sys.argv[3] if sys.argv[3] in ("x", "X") else "x"

    try:
        start_line = int(sys.argv[4])
        end_line = int(sys.argv[5])
    except ValueError:
        print("invalid selection range", file=sys.stderr)
        sys.exit(1)

    # Use the binary streams so CRLF and LF endings are preserved byte for byte.
    text = sys.stdin.buffer.read().decode("utf-8")
    result = transform(text, command, bullet, done, start_line, end_line)
    sys.stdout.buffer.write(result.encode("utf-8"))
    sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
