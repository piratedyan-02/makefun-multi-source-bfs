import os
import sys
from collections import deque


def solve_text(text):
    lines = text.splitlines()
    if not lines:
        return ""
    t = int(lines[0].strip() or 0)
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        if idx >= len(lines):
            break
        rows, cols = map(int, lines[idx].split())
        idx += 1
        grid = lines[idx:idx + rows]
        idx += rows
        # Flat multi-source BFS: every 'S' starts at distance 0.
        dist = [-1] * (rows * cols)
        queue = deque()
        for r, row in enumerate(grid):
            base = r * cols
            for c, ch in enumerate(row[:cols]):
                if ch == "S":
                    dist[base + c] = 0
                    queue.append(base + c)
        total = 0
        while queue:
            cell = queue.popleft()
            r, c = divmod(cell, cols)
            d = dist[cell] + 1
            # Four neighbours, bounds-checked on the flat index.
            if r > 0:
                nb = cell - cols
                if dist[nb] < 0 and grid[r - 1][c] != "#":
                    dist[nb] = d
                    total += d if grid[r - 1][c] == "." else 0
                    queue.append(nb)
            if r + 1 < rows:
                nb = cell + cols
                if dist[nb] < 0 and grid[r + 1][c] != "#":
                    dist[nb] = d
                    total += d if grid[r + 1][c] == "." else 0
                    queue.append(nb)
            if c > 0:
                nb = cell - 1
                if dist[nb] < 0 and grid[r][c - 1] != "#":
                    dist[nb] = d
                    total += d if grid[r][c - 1] == "." else 0
                    queue.append(nb)
            if c + 1 < cols:
                nb = cell + 1
                if dist[nb] < 0 and grid[r][c + 1] != "#":
                    dist[nb] = d
                    total += d if grid[r][c + 1] == "." else 0
                    queue.append(nb)
        out.append(str(total))
    return "\n".join(out) + ("\n" if out else "")


def main():
    inputs = []
    if os.path.isdir("/input"):
        inputs = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if inputs:
        os.makedirs("/output", exist_ok=True)
        for name in inputs:
            with open(os.path.join("/input", name)) as fh:
                result = solve_text(fh.read())
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
