import ast
import pathlib
import sys

src = pathlib.Path(__file__).with_name("app.py").read_text()
ast.parse(src)
if "/healthz" not in src:
    print("healthz endpoint missing")
    sys.exit(1)
print("py tests passed")
