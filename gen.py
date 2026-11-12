# Purpose: generate original pixel-art families and retain their reference programs.
# Scope: deterministic code-only data with disjoint geometry, palette, and position splits.
import colorsys
import hashlib
import random

import numpy as np

from dsl import COLOURS, Command, fenced, parse, render

TRAIN_FAMILIES = ("spaceship", "mushroom", "robot", "house", "tree", "fish")
HELDOUT_FAMILIES = ("duck", "cactus")


def palette(index):
    colours = [(12, 16, 24), (35, 39, 49), (244, 246, 250)]
    for hue in (0.0, 0.075, 0.15, 0.36, 0.60, 0.78):
        rgb = colorsys.hsv_to_rgb(
            (hue + index * 0.013) % 1, 0.72 - index * 0.025, 0.92 - index * 0.017
        )
        colours.append(tuple(round(c * 255) for c in rgb))
    return dict(zip(COLOURS, colours, strict=True))


def primitives(family, rng):
    w, h = rng.randint(21, 26), rng.randint(21, 26)
    commands = []

    def add(op, *args):
        commands.append(Command(op, tuple(args[:-1]), args[-1]))

    def rect(x, y, width, height, colour):
        add("rect", x, y, width, height, colour)

    primary = rng.choice(("red", "blue", "purple", "green"))
    eye_y = rng.randint(6, 10)
    eye_x = rng.randint(6, 9)
    detail = rng.randint(2, 5)
    if family == "robot":
        rect(1, 2, w - 2, h - 5, primary)
        rect(4, 4, w - 8, rng.randint(7, 10), "white")
        rect(eye_x, eye_y, 2, 2, "black")
        rect(w - eye_x - 2, eye_y, 2, 2, "black")
        rect(eye_x, h - 10, w - 2 * eye_x, detail, "yellow")
        rect(3, h - 3, 5, 3, "black")
        rect(w - 8, h - 3, 5, 3, "black")
        rect(w // 2, 0, detail, 2, "yellow")
    elif family == "house":
        rect(1, h // 3, w - 2, h - h // 3, primary)
        for tier in range(4):
            rect(2 * tier, h // 3 - 2 * (tier + 1), w - 4 * tier, 2, "orange")
        rect(w // 2 - 2, h - 9, detail, 9, "black")
        rect(eye_x - 3, h // 2, 4, detail, "yellow")
        rect(w - eye_x, h // 2, 3, detail, "yellow")
    elif family == "mushroom":
        rect(w // 2 - 4, h // 2 - 2, 8, h - h // 2 + 2, "white")
        rect(0, 3, w, h // 2 - 1, primary)
        rect(3, 0, w - 6, 3, primary)
        rect(eye_x - 3, 5, detail, detail, "white")
        rect(w - eye_x, 4, 3, detail, "white")
        rect(w // 2, h // 2 - 3, detail, 2, "white")
        add("px", w // 2 - 2, h - 4, "black")
        add("px", w // 2 + 2, h - 4, "black")
    elif family == "tree":
        rect(w // 2 - 3, h // 2, 6, h - h // 2, "orange")
        add("circle", w // 2, 9, min(w // 2 - 1, 10), "green")
        rect(1, 9, w - 2, rng.randint(5, 9), "green")
        rect(eye_x - 2, 6, detail, 3, "yellow")
        rect(w - eye_x - 2, 12, detail, 2, "red")
    elif family == "fish":
        add("circle", w // 2 + 1, h // 2, min(h // 2 - 1, 10), primary)
        rect(0, h // 2 - 5, w // 3, 10, "orange")
        rect(eye_x, h // 2 - detail, detail, 2 * detail, primary)
        rect(w - 7, eye_y, 3, 3, "white")
        add("px", w - 5, eye_y + 1, "black")
        add("line", w // 2, h - 3, w // 2 + detail, h - 1, "orange")
    elif family == "spaceship":
        rect(w // 2 - 5, 3, 10, h - 5, primary)
        rect(1, h // 2, w - 2, h // 3, primary)
        rect(w // 2 - 3, 0, 6, 3, primary)
        rect(
            w // 2 - 3, eye_y, 6, detail + 1, "blue" if primary != "blue" else "yellow"
        )
        rect(eye_x - 3, h - 3, 4, 3, "orange")
        rect(w - eye_x - 1, h - 3, 3, 3, "yellow")
    elif family == "duck":
        add("circle", w // 2 - 1, h - 10, 9, "yellow")
        add("circle", w - 8, 6, 6, "yellow")
        rect(w - 5, 7, 5, 3, "orange")
        add("px", w - 7, 5, "black")
        rect(eye_x - 3, h - 11, detail + 4, 4, "orange")
    elif family == "cactus":
        rect(w // 2 - 4, 0, 9, h - 4, "green")
        rect(0, 7, w // 2, 6, "green")
        rect(0, 3, 5, 8, "green")
        rect(w // 2, 11, w - w // 2, 6, "green")
        rect(w - 5, 6, 5, 8, "green")
        rect(w // 2 - 6, h - 5, 13, 5, "orange")
        add("line", w // 2 - 2, detail, w // 2 - 2, h - 9, "yellow")
    else:
        raise ValueError(family)
    return commands, w, h


def icon(family, seed, stratum="train"):
    rng = random.Random(seed)
    commands, width, height = primitives(family, rng)
    shifted = stratum == "palettes_positions"
    x = rng.choice((0, 32 - width)) if shifted else rng.choice((3, 4, 5))
    y = rng.choice((0, 32 - height)) if shifted else rng.choice((3, 4, 5))
    moved = []
    for c in commands:
        args = list(c.args)
        args[0] += x
        args[1] += y
        if c.op == "line":
            args[2] += x
            args[3] += y
        moved.append(Command(c.op, tuple(args), c.colour))
    program = parse(fenced(moved))
    if not program.parse_ok or program.invalid_lines:
        return None
    target = render(program)
    if np.mean(target != 0) < 0.20:
        return None
    # Delete only demonstrably redundant commands; do not claim global optimality.
    for i in reversed(range(len(moved))):
        candidate = moved[:i] + moved[i + 1 :]
        if np.array_equal(render(fenced(candidate)), target):
            moved = candidate
    palette_id = rng.choice((3, 4, 5)) if shifted else rng.choice((0, 1, 2))
    colours = palette(palette_id)
    rgb = np.array([colours[c] for c in COLOURS], dtype=np.uint8)[target]
    return {
        "id": f"{stratum}-{family}-{seed}",
        "family": family,
        "seed": seed,
        "stratum": stratum,
        "geometry_id": geometry_id(fenced(moved), (x, y)),
        "image_hash": hashlib.sha256(rgb.tobytes()).hexdigest(),
        "palette_id": palette_id,
        "palette": colours,
        "position": [x, y],
        "reference": fenced(moved),
        "L_ref": len(moved),
    }


def geometry_id(reference, position):
    canonical = []
    for command in parse(reference).commands:
        args = list(command.args)
        args[0] -= position[0]
        args[1] -= position[1]
        if command.op == "line":
            args[2] -= position[0]
            args[3] -= position[1]
        canonical.append((command.op, tuple(args)))
    return hashlib.sha256(repr(canonical).encode()).hexdigest()


def generate(count, families, stratum, seed, used_geometry=None, used_images=None):
    used_geometry = set() if used_geometry is None else used_geometry
    used_images = set() if used_images is None else used_images
    records, attempt = [], 0
    while len(records) < count:
        if attempt > max(10000, count * 1000):
            raise RuntimeError("generator exhausted distinct geometry")
        family = families[len(records) % len(families)]
        record = icon(family, seed + attempt, stratum)
        attempt += 1
        if (
            record is None
            or record["geometry_id"] in used_geometry
            or record["image_hash"] in used_images
        ):
            continue
        records.append(record)
        used_geometry.add(record["geometry_id"])
        used_images.add(record["image_hash"])
    return records


def target(record):
    return render(record["reference"])


def rgb_image(record):
    colours = np.array([record["palette"][c] for c in COLOURS], dtype=np.uint8)
    return colours[target(record)]
