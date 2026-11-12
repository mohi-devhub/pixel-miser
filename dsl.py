# Purpose: parse Pixel Miser's drawing language and render its commands safely.
# Scope: integer raster operations using numpy; model output is never executed.
import re
from dataclasses import dataclass

import numpy as np

SIDE = 32
COLOURS = ("bg", "black", "white", "red", "orange", "yellow", "green", "blue", "purple")
ARITY = {"rect": 4, "line": 4, "circle": 3, "px": 2}


@dataclass(frozen=True)
class Command:
    op: str
    args: tuple[int, ...]
    colour: str

    def __str__(self):
        return " ".join([self.op, *map(str, self.args), self.colour])


@dataclass(frozen=True)
class Program:
    commands: tuple[Command, ...]
    parse_ok: bool
    invalid_lines: int
    attempted_lines: int
    error: str | None = None

    @property
    def invalid_fraction(self):
        return self.invalid_lines / max(1, self.attempted_lines)


def fenced(commands):
    return "```pixel\n" + "\n".join(map(str, commands)) + "\n```"


def parse(text):
    all_lines = text.splitlines()
    fences = [i for i, line in enumerate(all_lines) if re.match(r"^[ \t]*`{3,}", line)]
    if (
        len(fences) != 2
        or not re.fullmatch(r"[ \t]*```(?:pixel)?[ \t]*", all_lines[fences[0]])
        or not re.fullmatch(r"[ \t]*```[ \t]*", all_lines[fences[1]])
    ):
        return Program((), False, 0, 0, "expected one closed pixel fence")
    lines = [
        line.strip() for line in all_lines[fences[0] + 1 : fences[1]] if line.strip()
    ]
    if len(lines) > 256:
        return Program((), False, len(lines), len(lines), "command cap")
    commands, invalid, errors = [], 0, []
    for line in lines:
        parts = line.split()
        if (
            not parts
            or parts[0] not in ARITY
            or len(parts) != ARITY.get(parts[0], -2) + 2
        ):
            invalid += 1
            errors.append("unknown command or arity")
            continue
        if parts[-1] not in COLOURS or any(
            not re.fullmatch(r"-?[0-9]{1,10}", p) for p in parts[1:-1]
        ):
            invalid += 1
            errors.append("colour or integer")
            continue
        op, values = parts[0], tuple(map(int, parts[1:-1]))
        if (op == "rect" and min(values[2:]) <= 0) or (
            op == "circle" and values[2] < 0
        ):
            invalid += 1
            errors.append("negative size")
            continue
        clipped = list(values)
        coordinate_count = 2 if op in ("rect", "circle", "px") else 4
        for i in range(coordinate_count):
            clipped[i] = min(31, max(0, clipped[i]))
        if op == "rect":
            clipped[2] = min(clipped[2], SIDE - clipped[0])
            clipped[3] = min(clipped[3], SIDE - clipped[1])
        elif op == "circle":
            clipped[2] = min(31, clipped[2])
        invalid += tuple(clipped) != values
        commands.append(Command(op, tuple(clipped), parts[-1]))
    if errors:
        return Program((), False, invalid, len(lines), errors[0])
    return Program(tuple(commands), True, invalid, len(lines))


def draw(canvas, command):
    args, colour = command.args, COLOURS.index(command.colour)
    if command.op == "rect":
        x, y, w, h = args
        canvas[y : y + h, x : x + w] = colour
    elif command.op == "px":
        x, y = args
        canvas[y, x] = colour
    elif command.op == "circle":
        cx, cy, radius = args
        ys, xs = np.ogrid[:SIDE, :SIDE]
        canvas[(xs - cx) ** 2 + (ys - cy) ** 2 <= radius**2] = colour
    else:
        x, y, x2, y2 = args
        dx, dy = abs(x2 - x), -abs(y2 - y)
        sx, sy = (1 if x < x2 else -1), (1 if y < y2 else -1)
        error = dx + dy
        while True:
            canvas[y, x] = colour
            if (x, y) == (x2, y2):
                break
            twice = 2 * error
            if twice >= dy:
                error += dy
                x += sx
            if twice <= dx:
                error += dx
                y += sy


def render(program):
    program = parse(program) if isinstance(program, str) else program
    canvas = np.zeros((SIDE, SIDE), dtype=np.uint8)
    if program.parse_ok:
        for command in program.commands:
            draw(canvas, command)
    return canvas
