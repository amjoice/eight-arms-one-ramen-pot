import shutil
from pathlib import Path

def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG file")
    if len(data) > 1_048_576:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    print(f"Eight arms, one ramen pot: wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
