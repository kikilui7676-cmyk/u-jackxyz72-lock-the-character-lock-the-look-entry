import os
from pathlib import Path

LINES = [
"""LOCK:9-view sheet(front/3-4/profile×neutral/smile/shock)+turnaround. Paste ID verbatim every prompt:'Mira,9,round face,amber eyes#B45309,black bob+1 violet curl#7C3AED,freckles,teal hoodie#0F766E,yellow scarf#FACC15,navy pants,3.5-head,flat 3D clay'.Change only [ACTION][EMOTION].
SHOT:'[ID]+[action]+[85mm med-shot,eye-level,push-in]+[set,5600K soft key]+[style]+neg:extra fingers,new face,outfit change,text'.9:16,24fps,5s,CFG7,denoise.45.
CONTINUITY:seed421337;char-ref/IP-Adapter.85,LoRA.7(20imgs/1500steps);prev last frame=next ref;wardrobe/prop/bg bible+hex;eyeline,180°rule,cut-on-action,.3s J/L-cut.
SOUND:one voice profile/clone(girl,bright,165Hz,150wpm);VO first,animate to it;≤12words/5s,viseme lip-sync;VO-16LUFS,music-22,ambience-28,duck8dB;SFX on action.
QC:reject >1 anchor drift;upscale2×,interp24→48 pans,deflicker,inpaint hands.35;H264 1080×1920,8Mbps,BT709.
FIX:drift→ref.9/denoise.35;lip-off→VO±2f;flicker→reseed+deflicker;style shift→restore locks,drop new adjectives.""",
]
FORMULA = "\n".join(LINES)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
