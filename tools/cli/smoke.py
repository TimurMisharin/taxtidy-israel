"""Exercise the extracted local release with synthetic data and no Python on PATH."""

import json
import subprocess
import sys
import tempfile
from pathlib import Path


def smoke(bundle):
    with tempfile.TemporaryDirectory() as work:
        work = Path(work).resolve()
        case = work / "case"
        env = {
            "HOME": str(work),
            "PATH": str(work / "empty-path"),
            "PYTHONHOME": "/invalid",
        }

        def run(*args):
            return subprocess.check_output(args, cwd=work, env=env, text=True)

        python = bundle / "runtime/bin/python3"
        # Check the relocated interpreter, native crypto, and a real PDF worker.
        run(
            python,
            "-EsB",
            "-c",
            """
import sys, pathlib, pymupdf
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
assert sys.version_info[:3] == (3, 15, 2)
assert pathlib.Path(sys.base_prefix).resolve() == pathlib.Path(sys.executable).resolve().parents[1]
assert Cipher(algorithms.AES(bytes(32)), modes.ECB()).encryptor().update(bytes(16))
doc = pymupdf.open()
doc.new_page().insert_text((50, 60), "SYNTHETIC 2025")
doc.save("input.pdf")
""",
        )
        cli = bundle / "taxtidy"
        run(cli, "--help")
        json.loads(
            run(
                cli,
                "init",
                "--case-root",
                case,
                "--taxpayer-id",
                "fixture",
                "--years",
                "2025",
                "--synthetic",
            )
        )
        summary = json.loads(run(cli, "summary", "--case-root", case))
        if not summary["ok"]:
            raise RuntimeError(summary)
        pdf = json.loads(
            run(
                cli,
                "pdf",
                "--case-root",
                case,
                "--owner",
                "fixture",
                "--tax-year",
                "2025",
                "--purpose",
                "test",
                "--authorized",
                "--input",
                work / "input.pdf",
            )
        )
        if not pdf["ok"] or pdf["documents"][0]["status"] != "needs_review":
            raise RuntimeError(pdf)


if __name__ == "__main__":
    smoke(Path(sys.argv[1]).resolve())
