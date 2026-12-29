"""python -m stickman.adopt DIR : keep the scene and texts of a make run in the repo, for editing. Runs none of it."""
import json
import sys
from pathlib import Path

from stickman.publish import ROOT, keep_scene, read_fresh


def main(folder: Path, drafts: Path = ROOT / "stickman" / "drafts") -> None:
    e = read_fresh(folder)
    if e is None:
        raise SystemExit("no video in that run")
    keep_scene(folder, e["slug"])
    drafts.mkdir(exist_ok=True)
    meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    (drafts / f"{e['slug']}.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
    print("saved", e["slug"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
