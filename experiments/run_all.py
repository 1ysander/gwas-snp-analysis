"""Run every numbered experiment in order."""
import ast
import runpy
from pathlib import Path

for path in sorted(Path(__file__).parent.glob("[0-9][0-9]_*.py")):
    question = ast.get_docstring(ast.parse(path.read_text()))
    print("\n", path.name[:2], question)
    runpy.run_path(str(path))
