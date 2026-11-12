<!-- Purpose: candidate strong prompt for the local token-cost probe. -->
<!-- Scope: freeze the final prompt and full RGB mapping before Phase 1 sampling. -->
Redraw the target pixel art on a 32x32 canvas. Coordinates start at (0,0), top left; x increases right and y down. Use as few commands as possible while matching every pixel. Prefer large rectangles, lines and circles over individual pixels. Do not explain your answer.
Think briefly, then output the program in a single ```pixel block. The block is required.

The target was enlarged to 256x256 using nearest neighbours. Each 8x8 block is one canvas pixel. Palette: bg=#000000, black=#202020, white=#ffffff, red=#e04040, orange=#ff9933, yellow=#ffdd44, green=#44bb66, blue=#4060e0, purple=#9955cc. Use the names, not hex values.

Commands, one per line, integer arguments:
rect x y w h color: filled rectangle, x<=pixel_x<x+w and y<=pixel_y<y+h; positive w,h.
line x1 y1 x2 y2 color: inclusive integer Bresenham line.
circle cx cy r color: filled pixels with (x-cx)^2+(y-cy)^2<=r^2; r>=0.
px x y color: one pixel.

Commands draw in order and overwrite earlier pixels. The canvas starts as bg. Keep coordinates in 0..31 and shapes within the canvas. At most 256 commands. No loops, comments, functions, or expressions. Return commands in one closed triple-backtick block tagged pixel. A worked image/program pair follows, then the target.
