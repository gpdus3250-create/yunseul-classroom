#!/usr/bin/env python3
"""MeloTTS 시험 번호 음성(n01~n30)만 다시 만든다. '1번.'을 [한번]으로 읽는 문제를 막기 위해
'일 번.'처럼 한자어 수사 글자로 넣어 생성한다. 다른 목소리 폴더와 문장 파일은 건드리지 않는다."""
import pathlib, subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]
out=ROOT/"voice"/"MELO"
D=['','일','이','삼','사','오','육','칠','팔','구']
def sino(n):
    t,o=divmod(n,10)
    return ((D[t] if t>1 else '')+'십' if t else '')+D[o]
from melo.api import TTS
model=TTS(language="KR",device="cpu")
speaker=model.hps.data.spk2id["KR"]
for n in range(1,31):
    text=f"{sino(n)} 번."
    target=out/f"n{n:02d}.mp3"; wav=out/f"n{n:02d}.wav"
    model.tts_to_file(text,speaker,str(wav),speed=1.0)
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-i",str(wav),"-codec:a","libmp3lame","-qscale:a","4",str(target)],check=True)
    wav.unlink()
    print(f"n{n:02d}: {text}",flush=True)
