import os

ENTRY = """1 SHEET: front/side/back/3-4,smile/frown/shock,wave/run,white bg;save hero. Verbatim anchor:'Milo,round face,amber eyes,black bowl-cut,teal#0E7C7B hoodie,mustard#E3A008 shorts,red#D62828 shoes,3-head tall,flat2D;same face/outfit/build.'
2 SHOT swap[]:'[anchor]+[action/face]+[place/props]+[close/med/wide,35mm]+[light-left]+[vector,thick outline] seed42 ref=hero0.7' Neg:'new face/hair/outfit/colours,age change,extra fingers/limbs,text,watermark.'
3 CONTINUITY: seed/ref/LoRA0.7;lock outfit/props/bg,change1/shot;3-5s/shot,cut on action,match eyeline;end frame=next start.
4 SOUND:1 voice[warm boy,pitch+2,150wpm,same room].VO first,<=12w/line,0.3s pauses;lip-sync,lips shut.Amb-24dB,music-18dB,duck6dB under VO;SFX=seen hits/steps.
5 FINISH:gen720p;reject drift/extra fingers/flicker;deflicker,interp12>24fps,upscale2x last;export1080x1920+16:9,H.264,24fps,AAC,-14LUFS.
FIX:drift>ref0.85,motion down;swap>repeat anchor/Neg;flicker>shorten+deflicker;lips>re-time,regen mouth;colour>hex in prompt."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
