from util import puzzle_input_as_lines

if __name__ == "__main__":
    grid = puzzle_input_as_lines("day03.txt")
    dim = len(grid)
    
    total = 0
    for y in range(dim):
        for x in range(dim):
            if grid[y][x] == '#':
                # Check for all possible square sizes where this tree is the top left
                for d in range(1, min(dim - x, dim - y)):
                    if grid[y][x + d] == grid[y + d][x] == grid[y + d][x + d] == '#':
                        total += 1

    print(total)
