#!/usr/bin/env python3
"""Unit tests for scripts/run-nc-doctests.py."""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
from pathlib import Path
import stat
import sys
import tempfile
import textwrap
import unittest

SCRIPT_PATH = Path(__file__).resolve().parent.parent / "scripts" / "run-nc-doctests.py"


def _load_module():
    spec = importlib.util.spec_from_file_location("run_nc_doctests", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


doctests = _load_module()


def _write_fake_nc(directory: Path) -> Path:
    script = directory / "fake_nc.py"
    script.write_text(
        textwrap.dedent(
            """\
            #!/usr/bin/env python3
            import sys
            from pathlib import Path
            mode, snippet = sys.argv[1], Path(sys.argv[2])
            text = snippet.read_text(encoding="utf-8")
            if "FAIL_HERE" in text:
                for idx, line in enumerate(text.splitlines(), start=1):
                    if "FAIL_HERE" in line:
                        print(f"{snippet}:{idx}:5: error: forced failure", file=sys.stderr)
                raise SystemExit(1)
            print(f"ok ({mode})")
            """
        ),
        encoding="utf-8",
    )
    wrapper = directory / "fake-nc"
    wrapper.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{script}" "$@"\n', encoding="utf-8")
    wrapper.chmod(wrapper.stat().st_mode | stat.S_IXUSR)
    return wrapper


class RunNcDoctestsTests(unittest.TestCase):
    def test_parse_info_string_modes(self) -> None:
        self.assertEqual(doctests.parse_info_string("nc"), (True, "check", None, None))
        self.assertEqual(doctests.parse_info_string("nc test"), (True, "test", None, None))
        self.assertEqual(doctests.parse_info_string("nc ignore -- sketch"), (True, "ignore", "sketch", None))
        is_nc, mode, _, err = doctests.parse_info_string("nc bogus")
        self.assertTrue(is_nc)
        self.assertIsNone(mode)
        self.assertIsNotNone(err)

    def test_extracts_nested_and_tilde_fences(self) -> None:
        md = "````nc\nlet s = \"```\";\n````\n\n~~~nc test\nassert(true);\n~~~\n"
        blocks, errors = doctests.extract_doctests_from_text(md, "guide.md")
        self.assertEqual(errors, [])
        self.assertEqual(len(blocks), 2)
        self.assertEqual(blocks[0].mode, "check")
        self.assertEqual(blocks[1].mode, "test")

    def test_unclosed_fence_fails(self) -> None:
        _, errors = doctests.extract_doctests_from_text("```nc\nfn main() {}\n", "broken.md")
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0].error_type, "unclosed-fence")

    def test_provenance_rewrite_and_execution(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            fake_nc = _write_fake_nc(d)
            md = d / "sample.md"
            md.write_text("# Demo\n\n```nc\nfn ok() {}\n```\n\n```nc\nfn bad() {\n  FAIL_HERE\n}\n```\n\n```nc ignore -- skip\n...\n```\n", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = doctests.main(["--nc-bin", str(fake_nc), "--json", str(md)])
            self.assertEqual(rc, 1)
            report = json.loads(buf.getvalue())
            self.assertEqual(report["passed"], 1)
            self.assertEqual(report["failed"], 1)
            self.assertEqual(report["skipped"], 1)
            self.assertIn(f"{md.as_posix()}:9:5", report["results"][1]["stderr"])

    def test_dry_run_skips_compiler(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            md = Path(td) / "dry.md"
            md.write_text("```nc\nfn main() {}\n```\n", encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = doctests.main(["--dry-run", "--json", str(md)])
            self.assertEqual(rc, 0)
            self.assertEqual(json.loads(buf.getvalue())["dry_run_count"], 1)


if __name__ == "__main__":
    unittest.main()
