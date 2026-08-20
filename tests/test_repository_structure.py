from pathlib import Path
import ast
import configparser

ROOT = Path(__file__).resolve().parents[1]

def plugin_dirs():
    return sorted((ROOT / "plugins").glob("tw_*"))

def test_seven_plugins_exist():
    assert len(plugin_dirs()) == 7

def test_required_plugin_files():
    for p in plugin_dirs():
        assert (p / "__init__.py").exists()
        assert (p / "metadata.txt").exists()
        assert (p / "icon.svg").exists()

def test_metadata_minimum_version():
    for p in plugin_dirs():
        cfg = configparser.ConfigParser()
        cfg.read(p / "metadata.txt", encoding="utf-8")
        assert cfg["general"]["qgisMinimumVersion"] == "3.34"

def test_class_factory_exists():
    for p in plugin_dirs():
        text = (p / "__init__.py").read_text(encoding="utf-8")
        assert "def classFactory(iface)" in text

def test_python_syntax():
    for p in plugin_dirs():
        for py in p.rglob("*.py"):
            ast.parse(py.read_text(encoding="utf-8"), filename=str(py))

def test_logo_is_present_and_not_ignored():
    assert (ROOT / "src/logo-tecprog-world.png").exists()
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8")
    active_lines = [
        line.strip() for line in ignored.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    assert "src/logo-tecprog-world.png" not in active_lines
