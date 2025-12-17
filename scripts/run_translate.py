import os
import sys
import shutil
import subprocess
from pathlib import Path

def ensure_backslash_alias(dir_path: str, filename: str):
    """Create a “compatibility copy” at container root whose name contains a backslash,
    to work around Windows-style paths being written into config files.
    """
    src = Path(dir_path) / filename                       # /artifacts/48k.model
    dst = Path("/") / f"{Path(dir_path).name}\\{filename}"  # /artifacts\48k.model (note: under /, the filename contains a backslash)

    if not src.exists():
        raise FileNotFoundError(f"Missing required file: {src}")

    if not dst.exists():
        shutil.copyfile(src, dst)  # Copy is more robust than a symlink
        print(f"Created alias: {dst} -> {src}")

def main():
    model_path = os.environ.get("MODEL_PATH", "/artifacts")
    src = os.environ.get("SRC", "/data/src.txt")
    out = os.environ.get("OUT", "/data/pred.txt")

    # Optional: align with your previous CLI arguments
    gpu_ranks = os.environ.get("GPU_RANKS", "")           # e.g. "0"
    compute_dtype = os.environ.get("COMPUTE_DTYPE", "")   # e.g. "fp32"

    # Key: create backslash-compatible files
    ensure_backslash_alias(model_path, "48k.model")
    ensure_backslash_alias(model_path, "vocab.json")

    cmd = [
        sys.executable, "-m", "eole.bin.main",
        "predict",
        "-model_path", model_path,
        "-src", src,
        "-output", out,
        "-verbose",
    ]
    if gpu_ranks:
        cmd += ["-gpu_ranks", gpu_ranks]
    if compute_dtype:
        cmd += ["-compute_dtype", compute_dtype]

    print("Running:", " ".join(cmd))
    subprocess.check_call(cmd)

if __name__ == "__main__":
    main()
