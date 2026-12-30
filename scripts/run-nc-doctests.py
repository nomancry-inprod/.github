#!/usr/bin/env python3
"""Doc-test bridge runner for the Nomancry (nc) ecosystem.

Scans Markdown files and directories for fenced ```nc / ~~~nc code blocks,
validates info-string modifiers and fence closure, executes extracted snippets
with `nc check` or `nc test`, and preserves exact `file:line` provenance.

Zero external dependencies; requires Python 3.11+.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Literal

SCHEMA_VERSION = 1
DEFAULT_NC_BIN = "nc"
DEFAULT_TIMEOUT_SECONDS = 30.0
MARKDOWN_EXTENSIONS = frozenset({".md", ".markdown"})
IGNORED_DIRS = frozenset({".git", ".hg", ".svn", "node_modules", "__pycache__"})

OPEN_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
IGNORE_PREFIX_RE = re.compile(r"^ignore(?:\s*(?:--|:|,)\s*|\s+)(.*)$")

Mode = Literal["check", "test", "ignore"]
Status = Literal["passed", "failed", "skipped", "dry-run", "error"]


@dataclass(frozen=True)
class DocTestBlock:
    file: str
    fence_line: int
    content_start_line: int
    fence_char: str
    fence_len: int
    info_string: str
    mode: Mode
    ignore_reason: str | None
    code: str


@dataclass(frozen=True)
class ParseError:
    file: str
    line: int
    error_type: str
    message: str


@dataclass(frozen=True)
class BlockResult:
    file: str
    fence_line: int
    content_start_line: int
    mode: Mode
    status: Status
    duration_ms: float
    ignore_reason: str | None = None
    exit_code: int | None = None
    message: str = ""
    stdout: str = ""
    stderr: str = ""


@dataclass(frozen=True)
class RunReport:
    schema_version: int
    dry_run: bool
    nc_bin: str
    files_scanned: int
    total_blocks: int
    passed: int
    failed: int
    skipped: int
    dry_run_count: int
    parse_errors_count: int
    errors: list[dict[str, object]]
    results: list[dict[str, object]]


def parse_info_string(info: str) -> tuple[bool, Mode | None, str | None, str | None]:
    stripped = info.strip()
    if not stripped:
        return (False, None, None, None)

    match = re.match(r"^([^\s,]+)(?:[\s,]+(.*))?$", stripped)
    if not match:
        return (False, None, None, None)

    lang = match.group(1)
    if lang.lower() != "nc":
        return (False, None, None, None)

    rest = (match.group(2) or "").strip()
    if not rest or rest == "check":
        return (True, "check", None, None)
    if rest == "test":
        return (True, "test", None, None)
    if rest == "ignore":
        return (True, "ignore", None, None)

    ignore_match = IGNORE_PREFIX_RE.match(rest)
    if ignore_match:
        reason = ignore_match.group(1).strip() or None
        return (True, "ignore", reason, None)

    return (
        True,
        None,
        None,
        f"unknown nc fence modifier {rest!r} (expected: check, test, ignore)",
    )


def _is_closing_fence(line: str, fence_char: str, fence_len: int) -> bool:
    pattern = rf"^ {{0,3}}{re.escape(fence_char)}{{{fence_len},}}[ \t]*$"
    return re.match(pattern, line) is not None


def extract_doctests_from_text(text: str, file_label: str) -> tuple[list[DocTestBlock], list[ParseError]]:
    blocks: list[DocTestBlock] = []
    errors: list[ParseError] = []
    active: dict[str, object] | None = None
    lines = text.replace("\r\n", "\n").replace("\r", "\n").splitlines()

    for line_no, line in enumerate(lines, start=1):
        if active is not None:
            fence_char = str(active["fence_char"])
            fence_len = int(active["fence_len"])  # type: ignore[arg-type]
            if _is_closing_fence(line, fence_char, fence_len):
                if active["is_nc"] and active["mode"] is not None:
                    code_lines: list[str] = active["lines"]  # type: ignore[assignment]
                    code = "\n".join(code_lines) + ("\n" if code_lines else "")
                    blocks.append(
                        DocTestBlock(
                            file=file_label,
                            fence_line=int(active["fence_line"]),  # type: ignore[arg-type]
                            content_start_line=int(active["content_start_line"]),  # type: ignore[arg-type]
                            fence_char=fence_char,
                            fence_len=fence_len,
                            info_string=str(active["info_string"]),
                            mode=active["mode"],  # type: ignore[arg-type]
                            ignore_reason=active["ignore_reason"],  # type: ignore[arg-type]
                            code=code,
                        )
                    )
                active = None
            else:
                code_lines = active["lines"]  # type: ignore[assignment]
                code_lines.append(line)
            continue

        open_match = OPEN_FENCE_RE.match(line)
        if not open_match:
            continue

        fence_token, info = open_match.group(1), open_match.group(2)
        fence_char = fence_token[0]
        if fence_char == "`" and "`" in info:
            continue

        is_nc, mode, ignore_reason, err_msg = parse_info_string(info)
        if is_nc and err_msg is not None:
            errors.append(ParseError(file=file_label, line=line_no, error_type="invalid-modifier", message=err_msg))

        active = {
            "fence_char": fence_char,
            "fence_len": len(fence_token),
            "fence_line": line_no,
            "content_start_line": line_no + 1,
            "info_string": info.strip(),
            "is_nc": is_nc,
            "mode": mode,
            "ignore_reason": ignore_reason,
            "lines": [],
        }

    if active is not None and active["is_nc"]:
        fence_char = str(active["fence_char"])
        fence_len = int(active["fence_len"])  # type: ignore[arg-type]
        fence_line = int(active["fence_line"])  # type: ignore[arg-type]
        errors.append(
            ParseError(
                file=file_label,
                line=fence_line,
                error_type="unclosed-fence",
                message=f"unclosed {fence_char * fence_len}nc code fence (opened at line {fence_line})",
            )
        )

    return blocks, errors


def discover_markdown_files(paths: Sequence[str]) -> tuple[list[Path], list[str]]:
    found: set[Path] = set()
    missing: list[str] = []
    for raw in paths:
        target = Path(raw)
        if not target.exists():
            missing.append(raw)
            continue
        if target.is_file():
            found.add(target)
        elif target.is_dir():
            for child in sorted(target.rglob("*")):
                if any(part in IGNORED_DIRS for part in child.parts):
                    continue
                if child.is_file() and child.suffix.lower() in MARKDOWN_EXTENSIONS:
                    found.add(child)
    return sorted(found, key=lambda p: p.as_posix()), missing


def rewrite_provenance(output: str, tmp_path: Path, file_label: str, content_start_line: int) -> str:
    if not output:
        return output
    candidates = sorted({str(tmp_path), str(tmp_path.resolve()), tmp_path.name}, key=len, reverse=True)
    path_alt = "|".join(re.escape(c) for c in candidates)
    line_ref_re = re.compile(rf"(?:{path_alt}):(\d+)(?::(\d+))?")

    def _replace(match: re.Match[str]) -> str:
        mapped_line = content_start_line + max(int(match.group(1)) - 1, 0)
        col = match.group(2)
        return f"{file_label}:{mapped_line}:{col}" if col is not None else f"{file_label}:{mapped_line}"

    rewritten = line_ref_re.sub(_replace, output)
    for c in (str(tmp_path.resolve()), str(tmp_path)):
        if c:
            rewritten = rewritten.replace(c, f"{file_label}:{content_start_line}")
    return rewritten


def resolve_nc_bin(nc_bin: str) -> str | None:
    if "/" in nc_bin or "\\" in nc_bin:
        candidate = Path(nc_bin)
        return str(candidate) if candidate.is_file() else None
    return shutil.which(nc_bin)


def run_block(block: DocTestBlock, nc_bin: str, timeout: float, dry_run: bool) -> BlockResult:
    start = time.monotonic()
    if block.mode == "ignore":
        return BlockResult(
            file=block.file,
            fence_line=block.fence_line,
            content_start_line=block.content_start_line,
            mode=block.mode,
            status="skipped",
            duration_ms=0.0,
            ignore_reason=block.ignore_reason,
            message=block.ignore_reason or "ignored",
        )
    if dry_run:
        return BlockResult(
            file=block.file,
            fence_line=block.fence_line,
            content_start_line=block.content_start_line,
            mode=block.mode,
            status="dry-run",
            duration_ms=0.0,
            message=f"would run: {nc_bin} {block.mode}",
        )

    with tempfile.TemporaryDirectory(prefix="nc-doctest-") as tmp_dir:
        snippet_path = Path(tmp_dir) / "snippet.nc"
        snippet_path.write_text(block.code, encoding="utf-8")
        try:
            proc = subprocess.run(
                [nc_bin, block.mode, str(snippet_path)],
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            elapsed_ms = (time.monotonic() - start) * 1000.0
            raw_out = exc.stdout if isinstance(exc.stdout, str) else (exc.stdout or b"").decode("utf-8", "replace")
            raw_err = exc.stderr if isinstance(exc.stderr, str) else (exc.stderr or b"").decode("utf-8", "replace")
            return BlockResult(
                file=block.file,
                fence_line=block.fence_line,
                content_start_line=block.content_start_line,
                mode=block.mode,
                status="failed",
                duration_ms=round(elapsed_ms, 2),
                message=f"timed out after {timeout:.1f}s",
                stdout=rewrite_provenance(raw_out, snippet_path, block.file, block.content_start_line),
                stderr=rewrite_provenance(raw_err, snippet_path, block.file, block.content_start_line),
            )
        except OSError as exc:
            return BlockResult(
                file=block.file,
                fence_line=block.fence_line,
                content_start_line=block.content_start_line,
                mode=block.mode,
                status="error",
                duration_ms=round((time.monotonic() - start) * 1000.0, 2),
                message=f"failed to execute {nc_bin!r}: {exc}",
            )

        elapsed_ms = round((time.monotonic() - start) * 1000.0, 2)
        stdout = rewrite_provenance(proc.stdout, snippet_path, block.file, block.content_start_line)
        stderr = rewrite_provenance(proc.stderr, snippet_path, block.file, block.content_start_line)
        status: Status = "passed" if proc.returncode == 0 else "failed"
        msg = "" if proc.returncode == 0 else f"`nc {block.mode}` exited with status {proc.returncode}"
        return BlockResult(
            file=block.file,
            fence_line=block.fence_line,
            content_start_line=block.content_start_line,
            mode=block.mode,
            status=status,
            duration_ms=elapsed_ms,
            exit_code=proc.returncode,
            message=msg,
            stdout=stdout,
            stderr=stderr,
        )


def format_human_report(report: RunReport) -> str:
    lines: list[str] = []
    for err in report.errors:
        lines.append(f"ERROR {err['file']}:{err['line']}: [{err['error_type']}] {err['message']}")
    for res in report.results:
        status = res["status"]
        loc = f"{res['file']}:{res['fence_line']}"
        mode = res["mode"]
        if status == "passed":
            lines.append(f"PASS  {loc} (nc {mode}, {res['duration_ms']}ms)")
        elif status == "skipped":
            reason = res.get("ignore_reason")
            lines.append(f"SKIP  {loc} (nc ignore){f' ({reason})' if reason else ''}")
        elif status == "dry-run":
            lines.append(f"DRY   {loc} (nc {mode})")
        else:
            lines.append(f"FAIL  {loc} (nc {mode}): {res.get('message', '')}")
            detail = str(res.get("stderr") or res.get("stdout") or "").strip()
            for sub in detail.splitlines():
                lines.append(f"      {sub}")
    summary = (
        f"Summary: files={report.files_scanned} blocks={report.total_blocks} "
        f"passed={report.passed} failed={report.failed} skipped={report.skipped}"
    )
    if report.dry_run:
        summary += f" dry_run={report.dry_run_count}"
    if report.parse_errors_count:
        summary += f" parse_errors={report.parse_errors_count}"
    lines.append(summary)
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract and run fenced `nc` doc-tests from Markdown files.")
    parser.add_argument("paths", nargs="*", default=["."], help="Markdown files or directories to scan.")
    parser.add_argument("--nc-bin", default=DEFAULT_NC_BIN, help="Path or name of the nc compiler binary.")
    parser.add_argument("--dry-run", action="store_true", help="Parse and validate without invoking compiler.")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Emit JSON summary to stdout.")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT_SECONDS, help="Per-snippet timeout (s).")
    args = parser.parse_args(argv)

    if args.timeout <= 0:
        print("error: --timeout must be a positive number", file=sys.stderr)
        return 2

    files, missing = discover_markdown_files(args.paths)
    if missing:
        for path in missing:
            print(f"error: path not found: {path}", file=sys.stderr)
        return 2

    nc_exec = args.nc_bin
    if not args.dry_run:
        resolved = resolve_nc_bin(args.nc_bin)
        if resolved is None:
            print(f"error: nc binary not found: {args.nc_bin}", file=sys.stderr)
            return 2
        nc_exec = resolved

    all_blocks: list[DocTestBlock] = []
    all_errors: list[ParseError] = []
    for md_path in files:
        file_label = md_path.as_posix()
        try:
            content = md_path.read_bytes().decode("utf-8")
        except OSError as exc:
            all_errors.append(ParseError(file=file_label, line=1, error_type="read-error", message=str(exc)))
            continue
        blocks, errors = extract_doctests_from_text(content, file_label)
        all_blocks.extend(blocks)
        all_errors.extend(errors)

    results = [run_block(b, nc_bin=nc_exec, timeout=args.timeout, dry_run=args.dry_run) for b in all_blocks]
    report = RunReport(
        schema_version=SCHEMA_VERSION,
        dry_run=args.dry_run,
        nc_bin=args.nc_bin,
        files_scanned=len(files),
        total_blocks=len(results),
        passed=sum(1 for r in results if r.status == "passed"),
        failed=sum(1 for r in results if r.status in {"failed", "error"}),
        skipped=sum(1 for r in results if r.status == "skipped"),
        dry_run_count=sum(1 for r in results if r.status == "dry-run"),
        parse_errors_count=len(all_errors),
        errors=[asdict(e) for e in all_errors],
        results=[asdict(r) for r in results],
    )

    print(json.dumps(asdict(report), indent=2) if args.json_output else format_human_report(report))
    return 1 if (report.failed > 0 or all_errors) else 0


if __name__ == "__main__":
    raise SystemExit(main())
