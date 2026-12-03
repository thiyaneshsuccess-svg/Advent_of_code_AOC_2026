
grid = []

while True:
    try:
        row = input().strip()
        if row:
            grid.append(row)
    except EOFError:
        break

rows = len(grid)
cols = len(grid[0])

count = 0

for r in range(rows):
    for c in range(cols):

        if grid[r][c] == '#':

            for k in range(1, min(rows-r, cols-c)):

                if (grid[r][c+k] == '#' and
                    grid[r+k][c] == '#' and
                    grid[r+k][c+k] == '#'):

                    count += 1

print(count)
