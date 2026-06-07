# Sample Document

A tour of common Markdown features that render in MkDocs Material.

## Headings and text

Plain paragraph with **bold**, *italic*, `inline code`, and a [link](https://example.com).

## Lists

- Item one
- Item two
    - Nested item
- Item three

1. First
2. Second
3. Third

## Code block

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(greet("world"))
```

## Table

| Column A | Column B | Column C |
| -------- | -------- | -------- |
| a1       | b1       | c1       |
| a2       | b2       | c2       |

## Admonition

!!! note
    Admonitions need the `admonition` extension (already enabled in `mkdocs.yml`).

!!! warning
    Use these to highlight gotchas.

## Blockquote

> Documentation is a love letter that you write to your future self.

## Footnote

A line with a footnote.[^1]

[^1]: The footnote text.
