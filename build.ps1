$ErrorActionPreference = 'Stop'

$source = Join-Path $PSScriptRoot 'main.cpp'
$output = Join-Path $PSScriptRoot 'bminor.exe'

& g++ -std=c++17 -O2 -Wall -Wextra -pedantic $source -o $output
exit $LASTEXITCODE
