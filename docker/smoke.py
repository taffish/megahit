"""Small offline installation and file-contract checks for this build."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def run(*args):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=180)
    if p.returncode:
        sys.stderr.buffer.write(p.stderr)
        raise SystemExit(f"{args[0]} exited {p.returncode}")
    return p.stdout


def tools():
    require(run("megahit", "--version").strip() == b"MEGAHIT r20261126", "driver version")
    help_text = run("megahit", "--help")
    require(b"Usage:" in help_text and b"--test" in help_text, "driver help")
    for name in ("megahit_core", "megahit_core_popcnt", "megahit_core_no_hw_accel", "megahit_toolkit"):
        binary = shutil.which(name)
        require(binary and b"not found" not in run("ldd", binary), name + " loader")
        require(run(name, "dumpversion").strip() == b"r20261126", name + " version")
    print("MEGAHIT tools OK")


def files():
    with tempfile.TemporaryDirectory(dir="/tmp", prefix="megahit-") as scratch:
        out = Path(scratch) / "self check"
        run("megahit", "--test", "-t", "1", "--keep-tmp-files",
            "--tmp-dir", scratch, "-o", str(out))
        data = (out / "final.contigs.fa").read_bytes()
        require(data.startswith(b">") and len(data.splitlines()) > 1, "missing test output")
        require((out / "done").is_file() and "ALL DONE" in (out / "log").read_text(), "unfinished")
        files = (out / "intermediate_contigs").glob("k*.contigs.fa")
        part = next(p for p in files if p.name.split(".")[1] == "contigs" and p.stat().st_size)
        k = part.name[1:].split(".")[0]
        require(run("megahit_toolkit", "contig2fastg", k, str(part)).startswith(b">"), "FASTG output")
    print("MEGAHIT files OK")


if __name__ == "__main__":
    {"tools": tools, "files": files}[sys.argv[1]]()
