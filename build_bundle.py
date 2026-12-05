"""Build a single-file app (dist/app.py) that embeds the swiftstat_core package.

Why: on Streamlit Community Cloud the app fails with ModuleNotFoundError when the
swiftstat_core folder is not uploaded. The bundle needs only app.py + requirements.txt.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORDER = ["config", "i18n", "io", "types", "quality", "assumptions", "methods", "recommend", "explain",
         "report", "sample", "reliability", "power", "insights", "ui_text"]


def main():
    sources = {}
    for name in ORDER:
        src = (ROOT / "swiftstat_core" / f"{name}.py").read_text(encoding="utf-8")
        assert "'''" not in src, name
        sources[name] = src
    digest = hashlib.sha1("".join(sources.values()).encode()).hexdigest()[:12]
    app = (ROOT / "app.py").read_text(encoding="utf-8")
    app_lines = [l for l in app.splitlines() if l.strip() != "from __future__ import annotations"]
    doc_end = app.index('"""', 3) + 3
    out = ['"""SwiftStat — single-file build (app + statistics core).',
           "",
           "Deploy: put this app.py and requirements.txt in a GitHub repo, then create the app on",
           "share.streamlit.io with main file app.py. Run locally: streamlit run app.py",
           f"Core build: {digest}",
           '"""',
           "from __future__ import annotations",
           "",
           "import sys as _sys",
           "import types as _types",
           "",
           "_SWIFTSTAT_SOURCES = {"]
    for name in ORDER:
        out.append(f'    "{name}": r\'\'\'{sources[name]}\'\'\',')
    out += ["}",
            f'_SWIFTSTAT_ORDER = {ORDER!r}',
            f'_SWIFTSTAT_BUILD = "{digest}"',
            "",
            "",
            "def _install_swiftstat_core():",
            '    pkg = _sys.modules.get("swiftstat_core")',
            '    if pkg is not None and getattr(pkg, "__bundled__", None) == _SWIFTSTAT_BUILD:',
            "        return",
            '    pkg = _types.ModuleType("swiftstat_core")',
            "    pkg.__path__ = []",
            '    pkg.__package__ = "swiftstat_core"',
            "    pkg.__bundled__ = _SWIFTSTAT_BUILD",
            '    _sys.modules["swiftstat_core"] = pkg',
            "    for _name in _SWIFTSTAT_ORDER:",
            '        _full = "swiftstat_core." + _name',
            "        _mod = _types.ModuleType(_full)",
            '        _mod.__package__ = "swiftstat_core"',
            '        _mod.__file__ = "<bundled swiftstat_core/" + _name + ".py>"',
            "        _sys.modules[_full] = _mod",
            "        exec(compile(_SWIFTSTAT_SOURCES[_name], _mod.__file__, \"exec\"), _mod.__dict__)",
            "        setattr(pkg, _name, _mod)",
            "",
            "",
            "_install_swiftstat_core()",
            "",
            "# ======================================================================= application"]
    body = "\n".join(app_lines)
    body = body[body.index('"""', body.index('"""') + 3) + 3:] if body.lstrip().startswith('"""') else body
    out.append(body.lstrip("\n"))
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "app.py").write_text("\n".join(out) + "\n", encoding="utf-8")
    (dist / "requirements.txt").write_text((ROOT / "requirements.txt").read_text(), encoding="utf-8")
    print("wrote", dist / "app.py", (dist / "app.py").stat().st_size, "bytes; build", digest)


if __name__ == "__main__":
    main()
