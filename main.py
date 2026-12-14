#!/usr/bin/env python3
"""TRIPLE-LOCK: reusable AI video formula — same hero, same voice, clean finish.

Writes one formula (<=1000 chars) to /output/entry.txt
(override with OUTPUT_PATH for local testing).
"""
import os
import sys

ENTRY = """TRIPLE-LOCK: same hero, same voice, clean finish.
1 FACE: Sheet front/3-4/profile/full-body+neutral/joy/fear/anger on grey. Freeze anchors (Mina: round face, teal bob #0E7C7B, amber eyes, mustard hoodie, 6-head, red satchel). LoRA 15-20 imgs@.75 else 3 refs face/outfit/full@.8; seed 424242.
2 SHOT: [CHAR anchor verbatim]+[action/pose]+[camera lens/move/size]+[light]+[style/line]; NEGATIVE extra fingers,face morph,hair/outfit change,new character,text. Lock wardrobe/props/bg per scene; end-frame N=start ref N+1; 3-5s, cut on action.
3 VOICE: One frozen profile: age/pitch/pace/accent/mic/room. Dialogue first, animate to it: lip-sync phonemes, mouth hold 2f, blink/3-4s. Voice -16 LUFS, music -28, ambience -32; SFX frame-cued to steps/hits.
4 FINISH: Gen 720p; reject drift/flicker>2f. Denoise+deflicker, interpolate 24fps, upscale 2x→1080x1920, H.264 16Mbps/AAC 320k.
FIX drift→ref .9+shorter shot; outfit swap→repeat anchor; lips off→retime audio; flicker→less motion+last-frame ref."""

PILLARS = ("seed", "ref", "voice", "lip-sync", "upscale", "negative", "lora", "flicker")


def validate(text: str) -> None:
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry is whitespace only")
    text.encode("utf-8")  # raises if not encodable
    low = text.lower()
    missing = [p for p in PILLARS if p not in low]
    if missing:
        raise ValueError(f"missing pillar keywords: {missing}")


def main() -> int:
    validate(ENTRY)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
