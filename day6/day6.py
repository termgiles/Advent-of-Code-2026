with open("input", 'r') as f:
    input = f.read().strip().split('\n')

given_connections = {int(line.split('-')[0]) : {int(c) for c in line.split('-')[1].split(',')} for line in input}
connections = {int(c): set() for light, neighbours in given_connections.items() for c in neighbours}

for key, neighbours in given_connections.items():
    if key not in connections:
        connections[key] = set()
    for light in neighbours:
        connections[light].add(key)
        connections[key].add(light)

corners = [key for key in connections if len(connections[key]) == 2]

def find_edges(corners, connections):
    start = corners[0]
    other_corners = corners[1:]
    next_edge_lights = [light for light in connections[start] if len(connections[light]) == 3]
    edge1 = [start, next_edge_lights[0]]
    edge2 = [start, next_edge_lights[1]]

    def find_edge(edge):
        while (frontier:= edge[-1]) not in other_corners:
            adjacent_lights = connections[frontier]
            for light in adjacent_lights:
                if len(connections[light]) ==3 and light not in edge or light in other_corners:
                       edge.append(light)
                       break
        return edge

    edge1 = find_edge(edge1)
    edge_2 = find_edge(edge2)
    return (edge1, edge2)

def fill_grid(connections, edge1, edge2):
    grid = [edge1]
    for row_start in edge2[1:]:
        previous_row = grid[-1]
        next_row = [row_start]
        for col_start in previous_row[1:]:
            for light in connections[next_row[-1]]:
                if light in connections[col_start] and light not in previous_row and light not in next_row:
                    next_row.append(light)
                    break
        grid.append(next_row)
    return grid


edge1, edge2 = find_edges(corners, connections)
grid = fill_grid(connections, edge1, edge2)
print(grid[int(len(grid) / 2)][int(len(grid[0]) / 2)])

# part 2
# The symmetry group of a square has 8 elements
# Only 1/4 rotation and one flip are needed

def flip_horizontal(grid):
    return grid[::-1]

def clockwise_90(grid): #pre-pending is expensive
    new_grid = [[] for row in grid]
    for j, _ in enumerate(grid[0]):
        i = len(grid) -1
        while i >= 0:
            new_grid[j].append(grid[i][j])
            i -= 1
    return new_grid

def find_coordinate(id, grid) -> (int, int):
    for j, row in enumerate(grid):
        for i, light in enumerate(row):
            if light == id:
                return (i, j)

def test_2_3(grid, offset):
    if (find_coordinate(2, grid) == (29 - offset[0], 59 - offset[1])
    and
    find_coordinate(3, grid) == (56 - offset[0], 35 - offset[1])):
        return True
    return False

def routine(grid):
    correct_orientation = False
    new_grid = grid
    iteration = 1
    while not correct_orientation:
        i, j = find_coordinate(1, new_grid)
        offset = (47 - i, 30 -j)
        correct_orientation = test_2_3(new_grid, offset)

        if correct_orientation:
            answer_coords = find_coordinate(2026, new_grid)
            return (answer_coords[0] + offset[0], answer_coords[1] + offset[1])
        if iteration % 4 == 0:
            new_grid = flip_horizontal(new_grid)
        new_grid = clockwise_90(new_grid)
        iteration += 1
        if iteration == 9:
            break

print(routine(grid))
