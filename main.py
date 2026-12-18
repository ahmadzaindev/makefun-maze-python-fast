# Bidirectional Level BFS on a Wall-Padded Byte Grid
#
# Each maze is padded with a one-cell wall border, so a neighbour is
# always index-1, index+1, index-width or index+width with no bounds
# checks and no wrap-around from a row's end to the next row's start.
# Walls are marked in a bytearray visited map by a C-speed translate;
# the same map records which side reached each cell (2 = from S,
# 3 = from E), and a plain list holds each reached cell's exact
# distance from its side. The search expands the smaller frontier one
# whole level at a time -- corridors stay cheap because their frontier
# is tiny, open grids because both searches meet in the middle -- and
# stops as soon as the two levels prove no shorter meeting edge exists.
import os
from os import listdir, path

# Byte -> visited mark: '#' (35) is a wall (1), everything else open (0).
_WALL = bytes(1 if i == 35 else 0 for i in range(256))


def shortest(block):
    """block: one maze as bytes, rows joined by LF, no trailing LF."""
    rows = block.split(b"\n")
    width = len(rows[0]) + 2
    border = b"#" * width
    grid = border + b"".join(b"#" + row + b"#" for row in rows) + border
    start = grid.find(83)  # 'S'
    goal = grid.find(69)  # 'E'
    visited = bytearray(grid.translate(_WALL))
    dist = [0] * len(grid)
    visited[start] = 2
    visited[goal] = 3
    front_s = [start]
    front_e = [goal]
    depth_s = 0  # distance of the cells in front_s from S
    depth_e = 0  # distance of the cells in front_e from E
    best = -1  # shortest meeting path found so far
    w = width
    while front_s and front_e:
        # Any path not yet found crosses between the two visited
        # regions, so it is longer than depth_s + depth_e + 1; once a
        # found path is that short, it is the shortest.
        if 0 <= best <= depth_s + depth_e + 1:
            return best
        if len(front_s) <= len(front_e):
            frontier, own, other = front_s, 2, 3
            depth = depth_s + 1
            depth_s = depth
        else:
            frontier, own, other = front_e, 3, 2
            depth = depth_e + 1
            depth_e = depth
        nxt = []
        append = nxt.append
        # The four neighbours are unrolled: building a tuple per cell
        # costs more than the checks it feeds on a large maze.
        for cell in frontier:
            nb = cell - 1
            mark = visited[nb]
            if mark == 0:
                visited[nb] = own
                dist[nb] = depth
                append(nb)
            elif mark == other:
                total = depth + dist[nb]
                if best < 0 or total < best:
                    best = total
            nb = cell + 1
            mark = visited[nb]
            if mark == 0:
                visited[nb] = own
                dist[nb] = depth
                append(nb)
            elif mark == other:
                total = depth + dist[nb]
                if best < 0 or total < best:
                    best = total
            nb = cell - w
            mark = visited[nb]
            if mark == 0:
                visited[nb] = own
                dist[nb] = depth
                append(nb)
            elif mark == other:
                total = depth + dist[nb]
                if best < 0 or total < best:
                    best = total
            nb = cell + w
            mark = visited[nb]
            if mark == 0:
                visited[nb] = own
                dist[nb] = depth
                append(nb)
            elif mark == other:
                total = depth + dist[nb]
                if best < 0 or total < best:
                    best = total
        if own == 2:
            front_s = nxt
        else:
            front_e = nxt
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(shortest(block.rstrip(b"\n")))
               for block in data.split(b"\n\n") if block.strip(b"\n")]
    os.makedirs(out_dir, exist_ok=True)
    with open(path.join(out_dir, name.replace(".in", ".out")), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
