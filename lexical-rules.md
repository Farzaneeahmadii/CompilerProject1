# Lexical rules

The scanner reads the source from left to right and keeps the original lexeme,
line, and column for every token. Whitespace is skipped. Both `// ...` and
`/* ... */` comments are recognized and retained in the token stream for
source-preserving highlighting.

| Token class | Rule |
|---|---|
| Identifier | `[A-Za-z_][A-Za-z0-9_]*` (maximum 256 characters) |
| Integer literal | `[0-9]+` (must fit in a signed 64-bit integer) |
| Boolean literal | `true\|false` |
| String literal | `"([^"\\\n]|\\.)*"` (maximum 256 characters) |
| Character literal | `'([^'\\\n]|\\.)'` (one 8-bit character) |
| Whitespace | `[ \t\r\n]+` |
| Line comment | `//[^\n]*` |
| Block comment | `/* ... */` |
| Two-character operators | `++`, `--`, `<=`, `>=`, `=<`, `=>`, `==`, `!=`, `&&`, `||` |
| One-character operators | `+ - * / % ^ ! < > =` |
| Separators | `( ) [ ] { } ; , :` |

The scanner also accepts `=<` and `=>` as two-character relational spellings, as shown in the project specification. The scanner uses maximal munch: it checks two-character operators before
single-character operators. After scanning an identifier, it checks the
keyword table (`array`, `boolean`, `char`, `else`, `for`, `function`, `if`,
`integer`, `print`, `return`, `string`, `true`, `false`, `void`, `while`).
Thus a complete keyword is classified as a keyword, while a longer name such
as `returnValue` remains an identifier.

An unknown character produces an `INVALID` token and scanning continues.
Unterminated strings and block comments, overlong identifiers and strings,
and integer values outside the signed 64-bit range are reported with their
source positions.
