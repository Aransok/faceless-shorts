"""Speak every line of a script with our narrator's voice through Qwen3-TTS (Apache 2.0), on a free GitHub runner. One run = one take."""
import json
import os
import re
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

HERE = Path(__file__).resolve().parent
script, take = os.environ["SCRIPT"], int(os.environ["TAKE"])
if not re.fullmatch(r"(long|scenes)/[a-z0-9_]{3,40}", script):
    raise SystemExit("bad script name")
lines = json.loads((HERE.parent / f"{script}.json").read_text(encoding="utf-8"))["lines"]
out = Path("out") / f"take{take}"
out.mkdir(parents=True, exist_ok=True)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.float32)
ref = dict(ref_audio=str(HERE / "ref.wav"), ref_text=(HERE / "ref.txt").read_text())
t0 = time.time()
for i, line in enumerate(lines):
    torch.manual_seed(1000 * take + i)
    wavs, sr = m.generate_voice_clone(text=line, language="English", **ref)
    sf.write(out / f"{i:03}.flac", np.asarray(wavs[0], "float32"), sr)
    print(f"{i + 1}/{len(lines)} {time.time() - t0:.0f}s", flush=True)
(out / "lines.json").write_text(json.dumps(lines), encoding="utf-8")   # last, so it only exists when every line is recorded
