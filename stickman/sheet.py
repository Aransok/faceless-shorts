"""python -m stickman.sheet <name> : all stills of a scene on one picture, to check them at a glance."""
import sys
from PIL import Image
from stickman.engine import OUT


def sheet(name: str, width: int = 330, cols: int = 5):
    files = sorted((OUT / name).glob("s_*.png"))
    h = width * 16 // 9
    out = Image.new("RGB", (cols * width, -(-len(files) // cols) * h))
    for i, f in enumerate(files):
        out.paste(Image.open(f).convert("RGB").resize((width, h), Image.LANCZOS), (i % cols * width, i // cols * h))
    path = OUT / name / "sheet.jpg"
    out.save(path, quality=88)
    return path


if __name__ == "__main__":
    print(sheet(sys.argv[1]))
