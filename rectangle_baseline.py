from itertools import chain, combinations, groupby

import numpy as np

from dsl import COLOURS, Command


def merge_rectangles(raster):
    """Merge identical horizontal colour runs on consecutive raster rows."""
    rectangles = []
    active = {}
    for y, row in enumerate(chain(raster, [()])):
        next_row = {}
        x = 0
        for colour, pixels in groupby(row):
            width = sum(1 for _ in pixels)
            if colour != 0:
                run = (x, width, colour)
                next_row[run] = active.pop(run, y)
            x += width

        for (x, width, colour), top in active.items():
            rectangles.append(
                Command("rect", (x, top, width, y - top), COLOURS[colour])
            )
        active = next_row
    return rectangles


def merge_overlapping_rectangles(raster):
    """Merge boxes when any extra pixels will be repainted by later colours."""
    runs = merge_rectangles(raster)
    counts = np.bincount(raster.ravel(), minlength=len(COLOURS))
    colours = sorted(
        (colour for colour in range(1, len(COLOURS)) if counts[colour]),
        key=lambda colour: -counts[colour],
    )
    commands = []
    for index, colour in enumerate(colours):
        name = COLOURS[colour]
        boxes = [command.args for command in runs if command.colour == name]
        allowed = np.isin(raster, colours[index:])
        while True:
            for i, j in combinations(range(len(boxes)), 2):
                x1, y1, w1, h1 = boxes[i]
                x2, y2, w2, h2 = boxes[j]
                x, y = min(x1, x2), min(y1, y2)
                right, bottom = max(x1 + w1, x2 + w2), max(y1 + h1, y2 + h2)
                if allowed[y:bottom, x:right].all():
                    boxes[i] = (x, y, right - x, bottom - y)
                    boxes.pop(j)
                    break
            else:
                break
        commands.extend(Command("rect", box, name) for box in boxes)
    return commands
