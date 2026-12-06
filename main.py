"""Milo locked-animation formula: writes the entry text.

Deterministic: no date, random, network, or environment input.
The formula is a fixed string; the program only writes it out.
"""

from pathlib import Path

ENTRY = (
    "LOCKED ANIMATION FORMULA: Milo the Orange Cat\n"
    "Template: '[CHAR] [ACTION] in [PLACE], [LIGHT], Pixar-style 3D, "
    "9:16, 24fps, slow motion, seed 42.'\n"
    "Steps: 1) Sheet+ref image. 2) Lock seed 42+style. "
    "3) Image-to-video scene 1. 4) Last frame = next first frame. "
    "5) Add voice/SFX/music. 6) Check locks, redo drift.\n"
    "Tools: Midjourney v7 stills, Kling 2.1 video, IPAdapter FaceID ref every scene, "
    "ElevenLabs voice, Resolve edit.\n"
    "Character: Milo, small orange tabby, big green eyes, blue knitted "
    "scarf; same sheet+ref+seed 42 every scene.\n"
    "Sound: Milo one ElevenLabs warm voice, same meow; soft rain Foley, gentle "
    "piano 70bpm, same key.\n"
    "Quality: 1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm light, "
    "slow push-in, low motion.\n"
    "S1: Milo walks alone in gentle rain, lantern unlit, grey-blue.\n"
    "S2: Lantern glows warm gold, rain turns to sparkles, Milo smiles.\n"
    "S3: Milo shares light with friends under one big umbrella.\n"
    "Carry-over: sheet+seed+ref+voice+style fixed; only action/light change."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
