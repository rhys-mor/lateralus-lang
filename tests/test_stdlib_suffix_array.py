import ast
import subprocess
import sys
from pathlib import Path

import pytest


def _run_ltl_program(source: str, tmp_path: Path) -> str:
    """Write a temporary .ltl file with *source*, run it via the Lateralus CLI,
    and return its stdout."""
    prog_path = tmp_path / "prog.ltl"
    prog_path.write_text(source)
    result = subprocess.run(
        [sys.executable, "-m", "lateralus_lang", "run", str(prog_path)],
        capture_output=True,
        text=True,
        cwd=str(Path(__file__).resolve().parent.parent),
        timeout=30,
    )
    assert result.returncode == 0, f"Program failed: {result.stderr}"
    return result.stdout.strip()


def _parse_output_line(line: str):
    """Parse a line of output that is expected to be a Python literal list."""
    return ast.literal_eval(line)


@pytest.mark.parametrize(
    "input_str,expected_sa,expected_lcp",
    [
        (
            "banana",
            [5, 3, 1, 0, 4, 2],
            [0, 1, 3, 0, 0, 2],
        ),
        (
            "",
            [],
            [],
        ),
        (
            "aaaa",
            [3, 2, 1, 0],
            [0, 1, 2, 3],
        ),
    ],
)
def test_suffix_array_and_lcp(input_str: str, expected_sa, expected_lcp, tmp_path):
    """Validate the stdlib suffix_array and lcp_array functions produce correct results."""
    program = f'''
let s = "{input_str}"
let sa = suffix_array(s)
let lcp = lcp_array(s, sa)
println(sa)
println(lcp)
'''
    out = _run_ltl_program(program, tmp_path)
    lines = out.splitlines()
    assert len(lines) >= 2, f"Expected at least two output lines, got: {out}"
    sa = _parse_output_line(lines[0])
    lcp = _parse_output_line(lines[1])
    assert sa == expected_sa, f"suffix_array({input_str!r}) = {sa}, expected {expected_sa}"
    assert lcp == expected_lcp, f"lcp_array({input_str!r}) = {lcp}, expected {expected_lcp}"