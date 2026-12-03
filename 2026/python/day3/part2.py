from util import puzzle_input_as_lines

if __name__ == "__main__":
    grid = puzzle_input_as_lines("day03.txt")
    dim = len(grid)

    def is_square(x, y, d, r):
        ne_x, ne_y = x + d - r, y + r
        se_x, se_y = x + d - 2*r, y + d
        sw_x, sw_y = x - r, y + d - r

        # A rotation is not valid if any of the coordinates
        # overflow the grid
        if not all((coord >= 0 and coord < dim) for coord in [ne_x, ne_y, se_x, se_y, sw_x, sw_y]):
            return False
        else:
            return grid[ne_y][ne_x] == grid[se_y][se_x] == grid[sw_y][sw_x] == '#'

    total = 0
    for y in range(dim):
        for x in range(dim):
            if grid[y][x] == '#':
                # Check for all possible squares where this tree is the top-most
                # (or top left in the non-rotated case)
                for d in range(1, dim):
                    for r in range(0, d):
                        """
                        Let grid[y][x] (the "starting corner") be called the NW corner regardless of rotation.
                        In the non-rotated case, we reach the NE corner by moving d units in the x-direction.

                        In the rotated case, r defines the amount of rotation, such that to reach the NE corner,
                        we move (d - r) units in the x-direction, and r units in the y-direction.
                        In other words, r represents the number of units from the original amount d that we now move
                        DOWN instead of RIGHT. r == 0 represents the non-rotated case

                        Then we can get the grid coordinates as follows:
                        NW: (x, y)
                        NE: ((x + d) - r, y + r)
                          = (x + d - r, y + r)
                        SE: ((x + d - r) - r, (y + r) + (d - r))
                          = (x + d - 2r, y + d)
                        SW: (x - r, y + (d - r))
                          = (x - r, y + d - r)
                        """
                        if is_square(x, y, d, r):
                            total += 1

    print(total)
