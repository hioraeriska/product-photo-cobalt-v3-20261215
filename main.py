# schedule: blind rounds 2026-12-14T10:05:00Z, 2026-12-14T20:05:00Z, final/deadline 2026-12-15T06:05:00Z
import os

FORMULA = (
    "FORMULA (swap only [PRODUCT], change nothing else): Photo: "
    "[PRODUCT: size+colour/material/finish+item], label square-on, centred, "
    "75% of 4:5, 12% headroom. [ANGLE: 45\u00b0 three-quarter at label height] "
    "[BACKGROUND: warm-white sweep, horizon hidden] "
    "[LIGHTING: 60x90cm softbox upper-left 45\u00b0, fill right 2:1, rim behind, "
    "shadow to 4 o'clock] [LENS: 85mm f/8, polariser] "
    "[STYLE: true colour, 5500K; no hands/props/text/glare/reflection/distortion]"
)
EXAMPLE = (
    "EXAMPLE: 250ml cobalt-glass pump bottle, matte pump, label square, "
    "centred 75% of 4:5, 12% headroom; 45\u00b0 at label height; warm-white sweep, "
    "horizon hidden; 60x90cm softbox upper-left 45\u00b0, fill right 2:1, rim behind, "
    "shadow 4 o'clock; 85mm f/8 polariser; true colour, 5500K; "
    "no hands/props/text/glare/reflection/distortion."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA + "\n" + EXAMPLE + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
