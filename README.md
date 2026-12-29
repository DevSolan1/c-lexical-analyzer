# C-Like Language Lexical Analyzer

A lexical analyzer (lexer/scanner) for a C-like programming language, built as a mini-project for a Principles of Compiler Design course.

## Overview

The lexer reads C-like source code and breaks it into a stream of categorized tokens, builds a symbol table of user-defined identifiers, and reports any lexical errors found in the source.

### Token Types Recognized

| Type | Examples |
|---|---|
| `KEYWORD` | `int`, `float`, `if`, `while`, `return`, ... |
| `IDENTIFIER` | `main`, `count`, `rate` |
| `INTEGER` | `0`, `10`, `255` |
| `FLOAT` | `3.14`, `2.5e-3` |
| `STRING` | `"hello world"` |
| `CHAR` | `'a'`, `'\n'` |
| `OPERATOR` | `+`, `<=`, `==`, `&&`, `++`, `->`, ... |
| `PUNCTUATION` | `(`, `)`, `{`, `}`, `;`, `,` |
| `COMMENT` | `// single line` and `/* block */` |

### Lexical Errors Detected

- **Bad identifier** — name starting with a digit (e.g. `9lives`)
- **Unterminated string literal** — string with no closing `"`
- **Unterminated block comment** — `/*` with no closing `*/`
- **Unknown character** — any character not part of the language (e.g. `@`)

## Usage

**Requires Python 3.7+** — no third-party dependencies.

```bash
# Run the built-in sample program (demonstrates all token types + errors)
python lexer.py

# Analyze your own C-like source file
python lexer.py myfile.c
```

### Example Output

```
TOKEN TYPE   LEXEME               POSITION
-------------------------------------------------------
KEYWORD      'int'                (line 1, col 1)
IDENTIFIER   'main'               (line 1, col 5)
PUNCTUATION  '('                  (line 1, col 9)
...

SUMMARY
-------------------------------------------------------
IDENTIFIER   3
KEYWORD      8
OPERATOR     12
...

SYMBOL TABLE (identifiers)
-------------------------------------------------------
main            used on lines [1]
count           used on lines [4, 9]

ERRORS
-------------------------------------------------------
Lexical error at line 14, col 9: Invalid number / identifier cannot start with a digit: '9lives'
```

## Test Files

The numbered `.c` files are test cases used to verify the lexer:

| File | Purpose |
|---|---|
| `00_quicktest.c` | Quick scratch test (basic mixed input) |
| `01_valid_basic.c` | Basic declarations and return |
| `02_operators.c` | All supported operators |
| `03_comments.c` | Single-line and block comments |
| `04_strings_chars.c` | String and char literals |
| `05_loops_keywords.c` | Control flow keywords |
| `06_numbers.c` | Integer and float literals |
| `07_error_bad_identifier.c` | Error: identifier starting with a digit |
| `08_error_unterminated_string.c` | Error: unclosed string literal |
| `09_error_unknown_char.c` | Error: unrecognized character |
| `10_error_unterminated_comment.c` | Error: unclosed block comment |
| `11_mixed_errors.c` | Multiple errors in one file |

Run any of them with:
```bash
python lexer.py 01_valid_basic.c
```

## Project Structure

```
.
├── lexer.py              # Main lexer implementation
├── 00_quicktest.c        # Quick scratch test file
├── 01_valid_basic.c      # Test cases (01–11)
├── ...
└── README.md
```

## Course

Principles of Compiler Design — Mini Project
