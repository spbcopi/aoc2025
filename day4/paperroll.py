"""Count forklift-accessible rolls of paper on a grid.

A roll (`@`) is accessible if fewer than four rolls are present
in its eight adjacent positions.

When run, the script will:
- If a file `day4/input.txt` exists, read the grid from that file.
- Otherwise, run the example from the prompt and print the accessible count
  and a visualization with accessible rolls marked as `x`.
"""
from pathlib import Path
from typing import List, Tuple


def parse_grid(lines: List[str]) -> List[List[str]]:
    return [list(line.rstrip('\n')) for line in lines if line.strip() != ""]


def neighbors(grid: List[List[str]], r: int, c: int) -> int:
    """Return number of `@` neighbors around position (r, c)."""
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@":
                count += 1
    return count


def find_accessible_positions(grid: List[List[str]]) -> List[Tuple[int, int]]:
    """Return list of positions (r,c) of `@` rolls accessible in current grid."""
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    positions: List[Tuple[int, int]] = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue
            if neighbors(grid, r, c) < 4:
                positions.append((r, c))
    return positions


def remove_positions(grid: List[List[str]], positions: List[Tuple[int, int]]) -> None:
    """Set the positions in grid to '.' to indicate removal."""
    for r, c in positions:
        grid[r][c] = "."


def total_removed(grid: List[List[str]], verbose: bool = True) -> Tuple[int, List[List[str]]]:
    """Remove accessible rolls repeatedly until none remain.

    Returns total removed and the final grid state. If `verbose` is True,
    prints per-round removal counts and the grid after each round.
    """
    grid = [row.copy() for row in grid]
    total = 0
    round_no = 0
    while True:
        positions = find_accessible_positions(grid)
        if not positions:
            break
        round_no += 1
        removed_this_round = len(positions)
        total += removed_this_round
        # print the grid showing 'x' for removed positions in this round
        # to match the prompt, build a temporary marked view
        marked = [row.copy() for row in grid]
        for r, c in positions:
            marked[r][c] = "x"
        if verbose:
            print(f"\nRemove {removed_this_round} rolls of paper (round {round_no}):")
            print_marked(marked)

        # actually remove them
        remove_positions(grid, positions)

    return total, grid


def count_accessible(grid: List[List[str]]) -> Tuple[int, List[List[str]]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    marked = [row.copy() for row in grid]

    accessible = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue
            if neighbors(grid, r, c) < 4:
                accessible += 1
                marked[r][c] = "x"

    return accessible, marked


def read_input() -> List[List[str]]:
    input_path = Path(__file__).with_name("input.txt")
    if input_path.exists():
        lines = input_path.read_text().splitlines()
        return parse_grid(lines)

    # fallback: example from the prompt
    example = [
        "..@@.@@@@.",
        "@@@.@.@.@@",
        "@@@@@.@.@@",
        "@.@@@@..@.",
        "@@.@@@@.@@",
        ".@@@@@@@.@",
        ".@.@.@.@@@",
        "@.@@@.@@@@",
        ".@@@@@@@@.",
        "@.@.@@@.@.",
    ]
    return parse_grid(example)


def print_marked(marked: List[List[str]]) -> None:
    for row in marked:
        print("".join(row))


def main() -> None:
    grid = read_input()
    accessible, marked = count_accessible(grid)
    print(f"Accessible rolls: {accessible}")
    #print_marked(marked)

    # Now repeatedly remove accessible rolls until none remain
    total, final_grid = total_removed(grid, verbose=True)
    print(f"\nTotal rolls removed after repeating process: {total}")
    #print("Final grid state:")
    #print_marked(final_grid)


if __name__ == "__main__":
    main()
