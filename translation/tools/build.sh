#!/bin/sh
set -e
cd "$(dirname "$0")/.."
mkdir -p build
echo "[1/2] xelatex ..."
xelatex -interaction=nonstopmode -halt-on-error main.tex > build/run1.log 2>&1 || { tail -40 build/run1.log; exit 1; }
echo "[2/2] xelatex ..."
xelatex -interaction=nonstopmode -halt-on-error main.tex > build/run2.log 2>&1 || { tail -40 build/run2.log; exit 1; }
cp main.pdf build/main.pdf
echo "OK: build/main.pdf"
grep -E "Output written|Warning: There were undefined|Overfull" build/run2.log | tail -20 || true
