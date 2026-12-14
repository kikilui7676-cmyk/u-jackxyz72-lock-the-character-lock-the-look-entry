"""Character-lock formula: freeze identity anchors before any motion work.
Repeat the same face, hair, outfit and palette wording in every prompt,
changing only the action and emotion slots so the model cannot drift.
Continuity comes from a fixed seed, reference frames and a wardrobe bible,
while one cloned voice recorded first keeps lip movement and timing honest.
"""

import os
from pathlib import Path

LINES = [
"""1 LOCK:9-view sheet(front/3-4/profile×neutral/smile/shock).Paste verbatim:"Mira,9,round face,amber eyes#B45309,black bob+1 violet curl#7C3AED,freckles,teal hoodie#0F766E,yellow scarf#FACC15,navy pants,3.5-head,clay 3D".Vary only[ACTION][EMOTION].
2 SHOT:"[ID]+[action]+[50mm med,eye-level,push-in]+[set,5600K soft key left]+[style]+neg:new face,outfit swap,extra fingers,text".9:16,24fps,5s,CFG7,denoise.45.
3 CONTINUITY:seed421337;ref/IP-Adapter.85,LoRA.7(20imgs,1500steps);last frame=next ref;wardrobe/prop/bg bible+hex;eyeline,180°rule,cut-on-action,.3s J/L-cuts.
4 SOUND:1 cloned voice(bright girl,165Hz,150wpm);VO first,animate to it;≤12words/5s,viseme lip-sync;VO-16LUFS,music-22,amb-28,duck8dB;SFX on action.
5 QC:reject >1 anchor drift;upscale2×,interp24→48fps,deflicker,inpaint hands.35;H264 1080×1920,8Mbps,BT709,AAC192k.
6 FIX:drift→ref.9/denoise.35;lip-off→VO±2frames;flicker→reseed+deflicker;style shift→restore locks,drop new adjectives;hands→crop/inpaint.""",
]
FORMULA = "\n".join(LINES)

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FORMULA + "\n", encoding="utf-8")

# Quality control closes the loop: compare each render against the anchor
# sheet, reject any shot where more than one anchor has wandered, and fix
# drift by strengthening the reference instead of inventing new adjectives.
# Sound is checked the same way, with dialogue, music and ambience kept in
# separate loudness lanes so the voice always sits clearly on top.

if __name__ == "__main__":
    main()
