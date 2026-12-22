"""Offline structural smoke checks for the SADHIN GUILD GLORY Railway bundle."""
from pathlib import Path
import ast
import json

ROOT = Path(__file__).resolve().parents[1]

# Parse every first-party Python file without importing network/game dependencies.
for path in ROOT.glob("*.py"):
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

app = (ROOT / "app.py").read_text(encoding="utf-8")
assert 'WEB_PORT = int(os.environ.get("PORT", "20000"))' in app
assert 'DATA_DIR = os.path.abspath(os.environ.get("DATA_DIR") or CURRENT_DIR)' in app
assert 'owner=owner_username' in app
assert 'return bool(owner) and owner == str(sess.get("username") or "")' in app
assert 'if len(unique_owners) == 1:' in app
assert 'async def main():' in app

for name in ("login.html", "dashboard.html", "index.html", "admin.html"):
    page = ROOT / "templates" / name
    content = page.read_text(encoding="utf-8")
    assert "Premium Midnight UI refresh" in content, name
    assert "</html>" in content.lower(), name

config = json.loads((ROOT / "railway.json").read_text(encoding="utf-8"))
assert config["deploy"]["startCommand"] == "python app.py"
assert (ROOT / "Procfile").read_text(encoding="utf-8").strip() == "web: python app.py"
print("PASS: Python AST, Railway config, owner isolation guards, and 4 HTML theme layers.")
