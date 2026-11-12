# Purpose: render the same strong image prompt for sampling and supervised training.
# Scope: explicit effort, code-generated worked example, and exact per-icon palette.
import base64
from functools import cache
from io import BytesIO

from PIL import Image
from tinker_cookbook import model_info
from tinker_cookbook.renderers import get_renderer
from tinker_cookbook.tokenizer_utils import get_tokenizer

from artifacts import ROOT
from budget import CFG
from dsl import COLOURS, Command, fenced, render
from gen import rgb_image


@cache
def renderer():
    model = CFG["model"]["id"]
    return get_renderer(
        model_info.get_recommended_renderer_name(model), get_tokenizer(model)
    )


def image_part(rgb, side):
    image = Image.fromarray(rgb).resize((side, side), Image.Resampling.NEAREST)
    data = BytesIO()
    image.save(data, format="PNG")
    return {
        "type": "image_url",
        "image_url": {
            "url": "data:image/png;base64," + base64.b64encode(data.getvalue()).decode()
        },
    }


def prompt_text(record, side):
    spec = (ROOT / "prompt.md").read_text().split("\n", 2)[2]
    start = spec.index("The target was enlarged")
    end = spec.index("Commands, one per line")
    colours = ", ".join(
        f"{c}=#{''.join(f'{v:02x}' for v in record['palette'][c])}" for c in COLOURS
    )
    return (
        spec[:start]
        + f"The target was enlarged to {side}x{side} using nearest neighbours. Each {side // 32}x{side // 32} block is one canvas pixel. Palette: {colours}. Use the names, not hex values.\n\n"
        + spec[end:]
    )


def messages(record, side):
    import numpy as np

    example = [
        Command("rect", (4, 6, 20, 12), "red"),
        Command("rect", (12, 2, 8, 24), "blue"),
    ]
    colours = np.array([record["palette"][c] for c in COLOURS], dtype=np.uint8)
    worked = colours[render(fenced(example))]
    return [
        {"role": "system", "content": prompt_text(record, side)},
        {
            "role": "user",
            "content": [
                image_part(worked, side),
                {"type": "text", "text": "Worked example."},
            ],
        },
        {"role": "assistant", "content": fenced(example)},
        {
            "role": "user",
            "content": [
                image_part(rgb_image(record), side),
                {
                    "type": "text",
                    "text": "Redraw this target. Use as few commands as possible.",
                },
            ],
        },
    ]


def prompt(record, side, effort=None):
    return renderer().build_generation_prompt(
        messages(record, side),
        effort=CFG["model"]["effort"] if effort is None else effort,
    )
