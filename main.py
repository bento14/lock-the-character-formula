import os

ENTRY = """1 SHEET: front/side/3-4,smile/frown/shock,white bg; save hero. Anchor verbatim/prompt: 'Milo,round face,amber eyes,black bowl-cut,teal hoodie,mustard shorts,red shoes,3-head tall,flat2D; same face/outfit/palette/build.'
2 SHOT: '[anchor]+[action/face]+[place/props]+[cam:close/med/wide,35mm]+[light-left]+[vector,thick outline] seed42 ref=hero' Neg:'new face/hair/outfit,extra fingers,text,watermark.'
3 CONTINUITY: same seed/ref/shot; LoRA/adapter0.7 if any. Lock wardrobe/props/bg; change1/shot; cut on action; match eyeline; end frame=next start.
4 SOUND: 1 voice preset/clone[warm boy,pitch+2,150wpm]. Record dialogue first,<=12w/line,0.3s pauses; lip-sync to VO,lips shut on pauses. Amb-24dB,music-18dB,duck6dB under VO; SFX only on seen hits/steps.
5 FINISH: gen720p; pick stable face/hands; deflicker,interp12>24fps,upscale2x last; export1080x1920/16:9,H.264,24fps,AAC,-14LUFS.
FIX: drift>ref up,motion down; swap>repeat anchor/Neg; flicker>shorten+deflicker; lips off>re-time,mouth regen."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
