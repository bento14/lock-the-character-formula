import os

ENTRY = """1 SHEET once: front/side/3-4, smile/frown/surprise, on white; save hero. Anchor verbatim every prompt: 'Pip, round face, black bowl-cut, teal hoodie, red shoes, 3 heads tall, flat 2D.'
2 SHOT (swap [] only): '[anchor]+[action/expression]+[place/props]+[close/medium/wide]+[light left]+storybook' Negative: 'new face/hair/outfit, extra fingers, text, watermark.'
3 CONTINUITY: same seed+hero ref 0.7 (LoRA/adapter if any); lock outfit/colours/props/background, change one thing/shot; cut on action, last frame starts next.
4 SOUND first: record one voice (same preset/clone/pitch/speed) before animating; lines under 12 words, 0.3s pauses; lip-sync mouth, shut in pauses. Ambience -24dB, music -18dB ducked 6dB; effects only on steps/hits.
5 FINISH: 720p, reject face/hand drift; deflicker, interpolate 12-24fps, upscale 2x last; export 1080x1920/16:9, H.264, 24fps, AAC, -14 LUFS.
FIX drift: reference up, motion down; swap: anchor/negative; flicker: shorten+deflicker; lips: re-time, redo mouth."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
