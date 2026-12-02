import copy

grids = {}
name = ""

def print_grid(grid):
    for y in range(0, 9):
        print("".join(grid[y]))
    print("")

def solve(grid):
    # Find the empty cell with the fewest candidates
    best_cell = None
    best_candidates = None

    for y in range(9):
        for x in range(9):
            if grid[y][x] != "0":
                continue

            # Numbers already used in this row
            used = set(grid[y])

            # Numbers already used in this column
            used.update(grid[i][x] for i in range(9))

            # Numbers already used in this 3x3 box
            box_y = (y // 3) * 3
            box_x = (x // 3) * 3

            for dy in range(3):
                for dx in range(3):
                    used.add(grid[box_y + dy][box_x + dx])

            # Calculate possible candidates
            candidates = set("123456789") - used

            # No possible candidate: this branch is invalid
            if not candidates:
                return False

            # Keep the cell with the fewest candidates
            if best_candidates is None or len(candidates) < len(best_candidates):
                best_cell = (x, y)
                best_candidates = candidates

                # Can't do better than one candidate
                if len(candidates) == 1:
                    break

        if best_candidates is not None and len(best_candidates) == 1:
            break

    # No empty cells left: puzzle solved
    if best_cell is None:
        return True

    x, y = best_cell

    # Try each candidate
    for d in best_candidates:
        grid[y][x] = d

        if solve(grid):
            return True

    # Backtrack
    grid[y][x] = "0"
    return False

with open("input.txt", mode="r") as f:
    lines = [x.strip() for x in f.readlines()]

    for l in lines:
        if l.startswith("Grid"):
            name = l
            grids[name] = []
        else:
            grids[name].append(list(l))

for g in grids.keys():
    if not solve(grids[g]):
        print("Could not solve grid", g)

res = 0

for g in grids.values():
    res += int("".join(g[0][:3]))

print(res)
