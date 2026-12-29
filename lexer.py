"""
Lexical Analyzer for a C-Like Programming Language
Principles of Compiler Design Mini-Project

Usage:
    python lexer.py              # runs the built-in sample program
    python lexer.py myfile.c     # analyzes a source file
"""
import re
import sys

KEYWORDS = {
    "int", "float", "double", "char", "void", "bool", "long", "short",
    "if", "else", "while", "for", "do", "switch", "case", "default",
    "break", "continue", "return", "struct", "const", "true", "false",
}

# Order matters: earlier patterns win. Error patterns sit next to the
# valid pattern they guard against.
TOKEN_SPEC = [
    ("COMMENT",       r"//[^\n]*|/\*[\s\S]*?\*/"),
    ("BAD_COMMENT",   r"/\*"),                                   # never closed
    ("FLOAT",         r"\d+\.\d+(?:[eE][+-]?\d+)?"),
    ("BAD_NUMBER",    r"\d+[A-Za-z_]\w*"),                       # e.g. 12abc
    ("INTEGER",       r"\d+"),
    ("STRING",        r'"(?:\\.|[^"\\\n])*"'),
    ("BAD_STRING",    r'"[^"\n]*'),                              # never closed
    ("CHAR",          r"'(?:\\.|[^'\\\n])'"),
    ("IDENTIFIER",    r"[A-Za-z_]\w*"),
    ("OPERATOR",      r"<<=|>>=|\+\+|--|<=|>=|==|!=|&&|\|\||<<|>>|\+=|-=|\*=|/=|%=|->"
                      r"|[+\-*/%=<>!&|^~?:]"),
    ("PUNCTUATION",   r"[(){}\[\];,.]"),
    ("NEWLINE",       r"\n"),
    ("WHITESPACE",    r"[ \t\r]+"),
    ("UNKNOWN",       r"."),                                     # any other char
]

MASTER = re.compile("|".join(f"(?P<{n}>{p})" for n, p in TOKEN_SPEC))

ERROR_MESSAGES = {
    "BAD_COMMENT": "Unterminated block comment",
    "BAD_NUMBER":  "Invalid number / identifier cannot start with a digit",
    "BAD_STRING":  "Unterminated string literal",
    "UNKNOWN":     "Unrecognized character",
}


class Token:
    def __init__(self, kind, value, line, col):
        self.kind, self.value, self.line, self.col = kind, value, line, col

    def __repr__(self):
        return f"{self.kind:<12} {self.value!r:<20} (line {self.line}, col {self.col})"


def tokenize(source):
    """Return (tokens, errors, symbol_table)."""
    tokens, errors, symbols = [], [], {}
    line, line_start = 1, 0

    for m in MASTER.finditer(source):
        kind, text = m.lastgroup, m.group()
        col = m.start() - line_start + 1

        if kind == "NEWLINE":
            line += 1
            line_start = m.end()
            continue
        if kind == "WHITESPACE":
            continue

        if kind == "COMMENT":
            # block comments may span several lines
            nl = text.count("\n")
            if nl:
                line += nl
                line_start = m.start() + text.rindex("\n") + 1
            continue

        if kind in ERROR_MESSAGES:
            errors.append(f"Lexical error at line {line}, col {col}: "
                          f"{ERROR_MESSAGES[kind]}: {text!r}")
            if kind == "BAD_COMMENT":
                break  # rest of file is swallowed by the comment
            continue

        if kind == "IDENTIFIER":
            if text in KEYWORDS:
                kind = "KEYWORD"
            else:
                symbols.setdefault(text, []).append(line)

        tokens.append(Token(kind, text, line, col))

    return tokens, errors, symbols


def report(source):
    tokens, errors, symbols = tokenize(source)

    print(f"{'TOKEN TYPE':<12} {'LEXEME':<20} POSITION")
    print("-" * 55)
    for t in tokens:
        print(t)

    print("\nSUMMARY")
    print("-" * 55)
    counts = {}
    for t in tokens:
        counts[t.kind] = counts.get(t.kind, 0) + 1
    for kind, n in sorted(counts.items()):
        print(f"{kind:<12} {n}")
    print(f"{'TOTAL':<12} {len(tokens)}")

    print("\nSYMBOL TABLE (identifiers)")
    print("-" * 55)
    for name, lines in symbols.items():
        print(f"{name:<15} used on lines {sorted(set(lines))}")

    print("\nERRORS")
    print("-" * 55)
    if errors:
        for e in errors:
            print(e)
    else:
        print("No lexical errors found.")


SAMPLE = '''// sample program
int main() {
    int count = 10;
    float rate = 3.14;
    char ch = 'a';
    /* loop until
       count reaches zero */
    while (count >= 0) {
        count--;
        if (count != 5 && rate < 4.0) {
            printf("count = %d", count);
        }
    }
    int 9lives = 3;      // error: bad identifier
    char *s = "oops;     // error: unterminated string
    int x = 5 @ 2;       // error: unknown character
    return 0;
}
'''

if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            report(f.read())
    else:
        report(SAMPLE)
