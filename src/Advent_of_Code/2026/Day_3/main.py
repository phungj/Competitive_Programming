def count_squares(r, c):
    max_dim = min(rows - r, cols - c)
    num_squares = 0

    for i in range(1, max_dim):
         if trees[r + i][c] == '#' and trees[r][c + i] == '#' and trees[r + i][c + i] == '#':
              num_squares += 1

    return num_squares

trees = []

with open('./input.txt', 'r') as file:
    trees = [list(line.rstrip("\n")) for line in file.readlines()]

rows = len(trees)
cols = len(trees[0])

num_squares = 0

for r in range(rows):
    for c in range(cols):
        if trees[r][c] == '#':
               num_squares += count_squares(r, c)

print(num_squares) 

