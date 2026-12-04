input = open("input", 'r').read().strip()

# part 1
# avoid double-counting by only projecting in the positive direction

grid = input.split('\n')
tree = '#'

row_len = len(grid[0])
col_len = len(grid)
rows_left = col_len

square_count = 0

for j, row in enumerate(grid):
    for i, point in enumerate(row):
        if point != tree:
            continue
        max_i = (row_len - i) if (row_len - i) < rows_left else rows_left
        for offset, point in enumerate(row[i: (i + max_i)]):
            if offset == 0:
                continue
            if point == tree and grid[j + offset][i] == tree and grid[j + offset][i + offset] == tree:
                square_count += 1
    rows_left -= 1

print(square_count)

# part 2
# each tree-tree relation defines one leg of an orthonormal basis
# we still only need to check forwards in the input

square_count_2 = 0

def square(coord1 : (int, int), coord2 : (int, int)):
    vector_1_2 = (coord2[0] - coord1[0], coord2[1] - coord1[1])
    vector_1_3 = (-vector_1_2[1], vector_1_2[0])

    point3 = (coord1[0] + vector_1_3[0], coord1[1] + vector_1_3[1])
    point4 = (point3[0] + vector_1_2[0], point3[1] + vector_1_2[1])

    return point3, point4

tree_coordinates = []

for j, row in enumerate(grid):
    for i, point in enumerate(row):
        if point == tree:
            tree_coordinates.append((i,j))

tree_set = set(tree_coordinates)

for n, point1 in enumerate(tree_coordinates):
    for point2 in tree_coordinates[(n + 1):]:
        point3, point4 = square(point1, point2)
        # beacuse 1/4 rotation of the vector from point 2 to point 4 gets point 1, we would double count
        if point3[0] <= point1[0] and point3[1] <= point1[1]:
            continue
        if point3 in tree_set and point4 in tree_set:
            square_count_2 += 1

print(square_count_2)

# Labelling is sadly confusing: here 'point 4' is the sum of the two basis. Clockwise labelling would call it point 3

# Explicit in-bounds check; for this input it is slower than doing the set-lookup anyway
'''
def out_of_bounds(point):
    if point[0] < 0 or point[0] >= row_len:
        return True
    if point[1] < 0 or point[1] >= col_len:
        return True
    return False
'''
