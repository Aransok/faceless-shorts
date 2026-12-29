"""Voice samples from Qwen3-TTS on a free GitHub runner (Apache 2.0). Not part of the daily work."""
import subprocess
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch
from qwen_tts import Qwen3TTSModel

HERE, OUT = Path(__file__).resolve().parent, Path("out")
LINES = [
    ("It's four in the morning, in London. And a woman, is shooting peas at your window.", "Quiet and mysterious like telling a secret, then amused disbelief on the word peas."),
    ("Everybody thinks a rooster crows because he sees the sun. Wrong.", "Cheerful and confident, then a short pause and a completely flat, dry 'Wrong'."),
    ("The fire crawls forward. It reaches a thread. The thread burns. And, CLANG! The weight falls on a metal plate!", "Slow, tense and quiet with pauses, building suspense, then suddenly loud and excited on CLANG."),
    ("Can you set it to five? No. To six? No. Is it off on Sundays? No!", "Hopeful curious questions, each answered by a dry No. The last No is annoyed and loud."),
    ("That is eighty angry people, before breakfast.", "Overwhelmed and dramatic, then dry humour on the last two words."),
    ("Alarm clocks were killing his job. He kept going anyway.", "Serious and a little sad, then warm and proud."),
    ("And every morning, at a quarter to four, something had to wake him up. ... It was an alarm clock!", "Slow and mysterious, a long pause, then delighted, laughing surprise."),
]


def save(name: str, parts: list, sr: int, t0: float) -> None:
    a = np.concatenate([x for p in parts for x in (np.asarray(p, "float32"), np.zeros(int(.35 * sr), "float32"))])
    OUT.mkdir(exist_ok=True)
    sf.write("tmp.wav", a, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "tmp.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=14", "-ar", "48000", "-b:a", "160k", str(OUT / f"{name}.mp3")], check=True)
    print(f"{name}: {len(a) / sr:.1f}s of speech in {time.time() - t0:.0f}s", flush=True)


def load(kind: str):
    return Qwen3TTSModel.from_pretrained(f"Qwen/Qwen3-TTS-12Hz-1.7B-{kind}", device_map="cpu", dtype=torch.float32)


torch.manual_seed(7)
m = load("Base")
t0 = time.time()
ref = dict(ref_audio=str(HERE / "ref.wav"), ref_text=(HERE / "ref.txt").read_text())
w = [m.generate_voice_clone(text=t, language="English", **ref) for t, _ in LINES]
save("voice_3_our_voice_big_model", [x[0][0] for x in w], w[0][1], t0)
del m
m = load("CustomVoice")
for speaker, name in (("Aiden", "voice_4_new_actor_aiden"), ("Ryan", "voice_5_new_actor_ryan")):
    t0 = time.time()
    w = [m.generate_custom_voice(text=t, language="English", speaker=speaker, instruct=i) for t, i in LINES]
    save(name, [x[0][0] for x in w], w[0][1], t0)
