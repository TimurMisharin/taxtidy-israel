"""Build a relocatable local TaxTidy CLI on the target OS with uv."""

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "taxtidy-israel"
SKILL = Path("skills/taxtidy-israel")
PYTHON = "3.15.2"


def copy_release_file(source, destination):
    info = source.lstat()
    if (
        source.resolve() != source
        or not stat.S_ISREG(info.st_mode)
        or info.st_nlink != 1
    ):
        raise ValueError(f"Expected a regular, unlinked release input: {source.name}")
    shutil.copy2(source, destination)


def stage_scripts(scripts):
    scripts.mkdir(parents=True)
    for filename in ("taxtidy.py", "case.py", "calculate.py", "pdf_tools.py"):
        copy_release_file(PLUGIN / SKILL / "scripts" / filename, scripts / filename)
    copy_release_file(ROOT / "tools/cli/cli_password.py", scripts / "cli_password.py")


def build(output):
    system, arch = platform.system(), platform.machine()
    targets = {("Darwin", "arm64"): "macos-arm64", ("Linux", "x86_64"): "linux-x86_64"}
    if (system, arch) not in targets:
        raise SystemExit(f"Unsupported CLI build target: {system} {arch}")
    version = json.loads((PLUGIN / "plugin.json").read_text())["version"]
    if not isinstance(version, str) or not re.fullmatch(
        r"[0-9]+\.[0-9]+\.[0-9]+", version
    ):
        raise ValueError("Invalid plugin release version")
    name = f"taxtidy-{version}-{targets[system, arch]}"
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as work:
        work = Path(work).resolve()
        bundle = work / name
        bundle.mkdir()
        # A dedicated install excludes developer packages from the shipped runtime.
        env = dict(os.environ, UV_PYTHON_INSTALL_DIR=str(work / "managed"))
        subprocess.run(
            ["uv", "--no-config", "python", "install", "--no-bin", PYTHON],
            env=env,
            check=True,
        )
        installed = subprocess.check_output(
            [
                "uv",
                "--no-config",
                "python",
                "find",
                "--system",
                "--managed-python",
                PYTHON,
            ],
            env=env,
            text=True,
        )
        runtime = bundle / "runtime"
        prefix = Path(installed.strip()).resolve().parents[1]
        if prefix.parent != work / "managed":
            raise RuntimeError("uv selected an interpreter outside the build directory")
        prefix.rename(runtime)
        python = runtime / "bin/python3"
        subprocess.run(
            [
                "uv",
                "--no-config",
                "pip",
                "install",
                "--python",
                str(python),
                "--break-system-packages",
                "--require-hashes",
                "--only-binary",
                ":all:",
                "--link-mode",
                "copy",
                "-r",
                str(ROOT / "tools/cli/requirements.lock"),
                "-c",
                str(PLUGIN / SKILL / "requirements.txt"),
                "-c",
                str(ROOT / "requirements-dev.lock"),
            ],
            env=env,
            check=True,
        )
        for filename in (
            "plugin.json",
            "LICENSE",
            "LICENSE-NOTICE.md",
            "THIRD_PARTY_NOTICES.md",
        ):
            copy_release_file(PLUGIN / filename, bundle / filename)
        skill = bundle / SKILL
        stage_scripts(skill / "scripts")
        rules = skill / "assets/rules"
        rules.mkdir(parents=True)
        for filename in ("2025.json", "services.json"):
            copy_release_file(
                PLUGIN / SKILL / "assets/rules" / filename, rules / filename
            )
        copy_release_file(ROOT / "tools/cli/taxtidy", bundle / "taxtidy")
        (bundle / "taxtidy").chmod(0o755)

        archive = work / f"{name}.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            tar.add(bundle, arcname=name)
        # Remove the build tree so an absolute reference cannot pass the smoke test.
        shutil.rmtree(bundle)
        with tempfile.TemporaryDirectory(prefix="taxtidy check ") as check:
            with tarfile.open(archive) as tar:
                tar.extractall(check, filter="data")
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "tools/cli/smoke.py"),
                    str(Path(check).resolve() / name),
                ],
                cwd=check,
                check=True,
            )
        with archive.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        checksum = work / f"{archive.name}.sha256"
        checksum.write_text(f"{digest}  {archive.name}\n")
        archive.replace(output / archive.name)
        checksum.replace(output / checksum.name)
        print(output / archive.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    build(parser.parse_args().output.resolve())
