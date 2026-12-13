"""Smoke test: the committed curriculum page is what the build script makes now.

handbook/curriculum.html is generated from skills/ and milestones/ by
scripts/build_curriculum_page.py. A skill edited without a rebuild leaves the public page
describing the old lesson, and nothing else notices. The build also validates the sources
(numeric cross-references, broken relative links), so a fault there fails here too.

Watch it fail:
    pytest -q                                   # green
    <change one word in any skills/*.md>        # break it
    pytest -q                                   # MUST go red
    git checkout <that file>                    # restore
"""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "build_curriculum_page.py"
COMMITTED = ROOT / "handbook" / "curriculum.html"


def _load_build():
    spec = importlib.util.spec_from_file_location("build_curriculum_page", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _text(path: Path) -> str:
    # Windows checkouts and Windows writes use CRLF; git stores LF. Compare content, not endings.
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def test_curriculum_page_matches_a_fresh_build(tmp_path):
    build = _load_build()
    build.OUT = tmp_path / "curriculum.html"
    build.main()  # exits non-zero if the sources fail validation
    assert _text(build.OUT) == _text(COMMITTED), (
        "handbook/curriculum.html is stale: run "
        "`python scripts/build_curriculum_page.py` and commit the result"
    )
