"""Run the six Day 6 pricing mutants one at a time and restore the code."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRICING = ROOT / "bookstore" / "pricing.py"
PATCH_DIR = ROOT / "experiments" / "mutation" / "patches"
OUT_DIR = ROOT / "evidence" / "Day6-Ece-pricing-mutants"
PYTHON = ROOT / ".venv" / "bin" / "python"

MUTANTS = [
    {
        "id": "M-P1",
        "operator": "relational",
        "old": "if premium and subtotal >= 10000:",
        "new": "if premium and subtotal > 10000:",
    },
    {
        "id": "M-P2",
        "operator": "relational",
        "old": "if subtotal >= 15000:",
        "new": "if subtotal > 15000:",
    },
    {
        "id": "M-P3",
        "operator": "arithmetic",
        "old": "return subtotal - discount + shipping_fee(subtotal, premium, express)",
        "new": "return subtotal + discount + shipping_fee(subtotal, premium, express)",
    },
    {
        "id": "M-P4",
        "operator": "Boolean",
        "old": "if premium and subtotal >= 10000:",
        "new": "if premium or subtotal >= 10000:",
    },
    {
        "id": "M-P5",
        "operator": "constant",
        "old": "        return 15\n",
        "new": "        return 16\n",
    },
    {
        "id": "M-P6",
        "operator": "constant",
        "old": "        return 500",
        "new": "        return 501",
    },
]

SUITES = {
    "starter": ["tests/test_starter.py"],
    "expanded": ["tests/test_pricing.py", "tests/test_orders.py"],
}


def run_suite(name, paths):
    for cached in (ROOT / "bookstore" / "__pycache__").glob("*.pyc"):
        cached.unlink()
    destination = OUT_DIR / f"{name}.txt"
    command = [str(PYTHON), "-m", "pytest", *paths, "-v", "--tb=line"]
    completed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    destination.write_text(completed.stdout + completed.stderr)
    failed = [
        line.removeprefix("FAILED ").strip()
        for line in completed.stdout.splitlines()
        if line.startswith("FAILED ")
    ]
    return completed.returncode, failed


def main():
    original = PRICING.read_text()
    PATCH_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    try:
        for mutant in MUTANTS:
            if original.count(mutant["old"]) != 1:
                raise SystemExit(f"{mutant['id']} does not match exactly once")
            PRICING.write_text(original.replace(mutant["old"], mutant["new"], 1))
            patch = subprocess.run(
                ["git", "diff", "--", "bookstore/pricing.py"],
                cwd=ROOT,
                check=True,
                capture_output=True,
                text=True,
            ).stdout
            (PATCH_DIR / f"{mutant['id']}.patch").write_text(patch)
            for suite, paths in SUITES.items():
                code, failed = run_suite(f"{mutant['id']}-{suite}", paths)
                print(f"{mutant['id']} {suite} exit {code} failed {len(failed)}")
                for item in failed:
                    print(f"  {item}")
    finally:
        PRICING.write_text(original)


if __name__ == "__main__":
    main()
