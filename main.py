"""World's worst alarm clock vs. an impossibly sleepy cat.

Six concepts were drafted; three were generated as AI images. The
winner — one desperate clock playing trumpet, drum and maracas at a
serene giant orange cat — was revised once for bigger expression
contrast, then saved as entry.png (1024x1024, caption-free). This
script copies that image to the output folder byte for byte.
"""

import hashlib
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def emit() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    source = HERE / "entry.png"
    destination = folder / "entry.png"
    shutil.copyfile(source, destination)
    if sha256_of(destination) != sha256_of(source):
        raise SystemExit("entry.png copy mismatch")
    print(f"alarm clock image verified ({destination.stat().st_size} bytes) -> {destination}")
    return destination


if __name__ == "__main__":
    emit()
