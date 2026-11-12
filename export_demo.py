# Purpose: export every locked icon's real stroke frames and seeded comparison GIFs.
# Scope: NumPy raster truth, static browser data, and no invented or executed model programs.
import base64
import hashlib
import json
from io import BytesIO

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from artifacts import ROOT, now, read_record, write_record
from dsl import COLOURS, Program, parse, render
from gen import rgb_image
from results import receipt_map


def png_url(rgb):
    stream = BytesIO()
    Image.fromarray(rgb).save(stream, format="PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(stream.getvalue()).decode()


def frames(icon, sample):
    program = parse(sample["text"])
    palette = np.array([icon["palette"][c] for c in COLOURS], dtype=np.uint8)
    commands = program.commands if program.parse_ok else ()
    images = [
        palette[render(Program(tuple(commands[:i]), True, 0, i))]
        for i in range(len(commands) + 1)
    ]
    assert np.array_equal(images[-1], palette[render(sample["text"])])
    return images


def description(icon, sample):
    images = frames(icon, sample)
    return {
        "F": sample["F"],
        "commands": sample["L"],
        "output_tokens": sample["output_tokens"],
        "finished": sample["parse_ok"]
        and sample["stop_reason"] not in ("length", "request_failure"),
        "truncated": sample["stop_reason"] == "length",
        "program": sample["text"],
        "frames": [png_url(rgb) for rgb in images],
        "final_rgb_sha256": hashlib.sha256(images[-1].tobytes()).hexdigest(),
    }


def gif(icon, base, trained, label):
    base_frames, trained_frames = frames(icon, base), frames(icon, trained)
    target = Image.fromarray(rgb_image(icon)).resize(
        (256, 256), Image.Resampling.NEAREST
    )
    font = ImageFont.load_default(size=20)
    small = ImageFont.load_default(size=16)
    exported = []
    final_step = max(len(base_frames), len(trained_frames)) - 1
    for index in range(final_step + 1):
        image = Image.new("RGB", (960, 450), "#f5f6f1")
        draw = ImageDraw.Draw(image)
        draw.text(
            (32, 18),
            f"Pixel Miser · pilot · {icon['family']}",
            fill="#19251c",
            font=font,
        )
        for x, title, rgb_frames, sample in (
            (32, "Target", None, None),
            (352, "Base · strong prompt", base_frames, base),
            (672, label, trained_frames, trained),
        ):
            draw.text((x, 64), title, fill="#19251c", font=font)
            frame = (
                target
                if rgb_frames is None
                else Image.fromarray(
                    rgb_frames[min(index, len(rgb_frames) - 1)]
                ).resize((256, 256), Image.Resampling.NEAREST)
            )
            image.paste(frame, (x, 100))
            count = (
                f"{icon['L_ref']} reference commands"
                if sample is None
                else (
                    f"{min(index, len(rgb_frames) - 1)}/{sample['L']} commands"
                    if sample["L"] is not None
                    else "No parseable program"
                )
            )
            draw.text((x, 368), count, fill="#19251c", font=small)
            if sample is not None:
                draw.text(
                    (x, 395),
                    f"F={sample['F']:.4f} · {sample['output_tokens']} output tokens",
                    fill="#536255",
                    font=small,
                )
        draw.text(
            (32, 426),
            "Actual programs · tokens include reasoning · deterministic locked test",
            fill="#536255",
            font=small,
        )
        exported.append(image)
    path = ROOT / f"demo/gifs/{icon['id']}.gif"
    path.parent.mkdir(parents=True, exist_ok=True)
    exported[0].save(
        path,
        save_all=True,
        append_images=exported[1:],
        duration=[300] * (len(exported) - 1) + [1500],
        loop=0,
        disposal=2,
        optimize=True,
    )
    with Image.open(path) as decoded:
        decoded.seek(decoded.n_frames - 1)
        pixels = np.array(decoded.convert("RGB"))
        for x, art in zip(
            (32, 352, 672), (rgb_image(icon), base_frames[-1], trained_frames[-1])
        ):
            expected = np.array(
                Image.fromarray(art).resize((256, 256), Image.Resampling.NEAREST)
            )
            assert np.array_equal(pixels[100:356, x : x + 256], expected)
    return {
        "path": str(path.relative_to(ROOT)),
        "frames": len(exported),
        "width": 960,
        "height": 450,
        "bytes": path.stat().st_size,
        "final_art_matches_numpy": True,
    }


def main():
    test = read_record(ROOT / "data/test.md")
    base = receipt_map("base")
    maps = {name: receipt_map(name) for name in ("sft", "rl")}
    maps = {name: value for name, value in maps.items() if value}
    if not base or not maps:
        raise RuntimeError("complete base and at least one trained evaluation required")
    mode = (
        read_record(ROOT / "evidence/phase3-mode.md")["mode"]
        if (ROOT / "evidence/phase3-mode.md").exists()
        else "GRPO"
    )
    labels = {"sft": "SFT", "rl": mode}
    data = {"models": {name: labels[name] for name in maps}, "icons": []}
    numbers = []
    for icon in test:
        b = base[(icon["id"], 0.0)]["samples"][0]
        item = {
            "id": icon["id"],
            "family": icon["family"],
            "stratum": icon["stratum"],
            "reference_commands": icon["L_ref"],
            "target": png_url(rgb_image(icon)),
            "base": description(icon, b),
            "models": {
                name: description(icon, lookup[(icon["id"], 0.0)]["samples"][0])
                for name, lookup in maps.items()
            },
        }
        data["icons"].append(item)
        numbers.append(
            {
                "id": icon["id"],
                "reference_commands": icon["L_ref"],
                "base": {
                    k: item["base"][k]
                    for k in ("F", "commands", "output_tokens", "finished")
                },
                "models": {
                    name: {
                        k: value[k]
                        for k in ("F", "commands", "output_tokens", "finished")
                    }
                    for name, value in item["models"].items()
                },
            }
        )
    (ROOT / "demo/data.js").write_text(
        "// Purpose: provide generated icons and actual saved-program frames to the static demo.\n// Scope: exported data only; regenerate with python -m export_demo.\nwindow.PIXEL_MISER="
        + json.dumps(data, separators=(",", ":"))
        + ";\n"
    )
    rng = np.random.default_rng(1729)
    buckets = [
        [r for r in test if r["stratum"] == "instances"],
        [r for r in test if r["stratum"] == "palettes_positions"],
        [r for r in test if r["family"] == "duck"],
        [r for r in test if r["family"] == "cactus"],
    ]
    chosen = [bucket[int(rng.integers(len(bucket)))] for bucket in buckets]
    final_name = next(reversed(maps))
    gifs = [
        gif(
            icon,
            base[(icon["id"], 0.0)]["samples"][0],
            maps[final_name][(icon["id"], 0.0)]["samples"][0],
            labels[final_name],
        )
        for icon in chosen
    ]
    write_record(
        ROOT / "evidence/demo-summary.md",
        {
            "at": now(),
            "icons": len(test),
            "models": list(maps),
            "gif_selection_seed": 1729,
            "selection_rule": "one seeded icon each from instances, palettes/positions, duck, and cactus; no output-based selection",
            "gifs": gifs,
            "raster_final_frames_match_numpy": True,
            "per_icon": numbers,
        },
        "Register demo values, seeded GIF selection, and exact final-frame verification.",
    )
    print(f"Exported {len(test)} icons and {len(gifs)} GIFs.")


if __name__ == "__main__":
    main()
