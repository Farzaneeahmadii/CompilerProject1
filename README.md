# B-Minor Compiler

Original project by Zahra Ahmadi.

## Build and run on Windows

Install GCC so that PowerShell can find g++, then run:

~~~powershell
.\build.ps1
.\bminor.exe --tokens examples/example.bminor
.\bminor.exe --ast examples/example.bminor
.\bminor.exe --ansi examples/example.bminor
.\bminor.exe --html examples/example.bminor | Set-Content -Encoding utf8 highlighted.html
~~~

## Build and run on Linux

~~~sh
g++ -std=c++17 -O2 -Wall -Wextra -pedantic main.cpp -o bminor
./bminor --ast examples/example.bminor
~~~

The token mode prints token kinds, lexemes, and source positions.
The AST mode prints the abstract syntax tree and shows missing type annotations
as `<null>`. The ANSI and HTML modes produce syntax-highlighted output for the
terminal and browser, respectively.

The compiler returns 0 on success, 1 for lexical or syntax errors, and 2 for
command-line or input-file errors.

## Run the tests

Build the compiler first, then run these tests with Python 3:

~~~sh
python -m unittest discover -s tests -v
~~~

The tests cover token positions, AST output, and diagnostics for invalid input.

## Project files

- `main.cpp`: lexer, AST, recursive-descent parser, recovery, and output.
- `grammar.ebnf`: grammar used by the parser.
- `lexical-rules.md`: token definitions and matching rules.
- `examples/example.bminor`: a valid sample program.
- `examples/invalid.bminor`: an intentionally invalid sample for diagnostics.
- `build.ps1`: Windows build script.
- `tests/test_cli.py`: command-line tests.

The parser uses a recursive-descent strategy. Expression parsing is organized
by precedence levels, avoiding left recursion. Syntax errors are reported and
the parser skips input to a semicolon or closing brace before continuing.

The B-Minor lecture handout describes `while` as a reserved word, but does not
include a `while` statement in the supported statement forms. For that reason,
`while` is tokenized as a keyword but is not parsed as a statement here.
