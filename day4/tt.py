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


def count_accessible(grid: List[List[str]]) -> Tuple[int, List[List[str]]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    marked = [row.copy() for row in grid]

    def neighbors(r: int, c: int) -> int:
        count = 0
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == "@":
                        count += 1
        return count

    accessible = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue
            if neighbors(r, c) < 4:
                accessible += 1
                marked[r][c] = "x"

    return accessible, marked


def read_input() -> List[List[str]]:
    input_path = Path(__file__).with_name("input1.txt")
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
    print_marked(marked)


if __name__ == "__main__":
    main()
