from pathlib import Path

from libparse import LibertyParser, __version__

assert __version__ == "0.56.0"
fixture = Path("smoke.lib")
fixture.write_text("library (example) { cell (BUF) { area : 1; } }\n", encoding="utf-8")
with fixture.open(encoding="utf-8") as stream:
    parser = LibertyParser(stream)
    assert not stream.closed

assert parser.ast.id == "library"
assert parser.ast.args == ["example"]
assert parser.ast.find("cell").args == ["BUF"]
