"""Two-color ant simulation.

Rules (ant standing on a cell):
  green pixel: turn right, set cell to white, step forward
  white pixel: turn left,  set cell to green, step forward

All cells start white. The ant starts at the centre facing up.
Usage: python ant.py [steps] [ascii_radius]
"""
import sys

WHITE, GREEN = 0, 1

# Directions in clockwise order: up, right, down, left
DIRS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def run(steps):
    grid = {}          # (x, y) -> colour; missing means white
    x, y = 0, 0
    d = 0              # index into DIRS, 0 = up

    for _ in range(steps):
        if grid.get((x, y), WHITE) == GREEN:
            d = (d + 1) % 4          # turn right
            grid[(x, y)] = WHITE     # swap for white
        else:
            d = (d - 1) % 4          # turn left
            grid[(x, y)] = GREEN     # swap for green
        dx, dy = DIRS[d]
        x, y = x + dx, y + dy        # step forward

    return grid, (x, y), d


def render(grid, ant, radius):
    ax, ay = ant
    lines = []
    for y in range(ay - radius, ay + radius + 1):
        row = []
        for x in range(ax - radius, ax + radius + 1):
            if (x, y) == ant:
                row.append("A")
            elif grid.get((x, y), WHITE) == GREEN:
                row.append("#")
            else:
                row.append(".")
        lines.append("".join(row))
    return "\n".join(lines)


if __name__ == "__main__":
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 11000
    radius = int(sys.argv[2]) if len(sys.argv) > 2 else 30

    grid, ant, heading = run(steps)
    green = sum(1 for c in grid.values() if c == GREEN)
    xs = [p[0] for p in grid] or [0]
    ys = [p[1] for p in grid] or [0]

    print(f"steps:        {steps}")
    print(f"green cells:  {green}")
    print(f"ant position: {ant}")
    print(f"bounding box: x {min(xs)}..{max(xs)}, y {min(ys)}..{max(ys)}")
    print()
    print(render(grid, ant, radius))
