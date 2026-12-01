with open("input.txt", 'r') as f:
    input = [int(line) for line in f.read().strip().split('\n')]

# part 1

sorted_gizmos = sorted(input)
gizmo_groups = []

while sorted_gizmos:
    group = [sorted_gizmos.pop()]
    while sorted_gizmos and group[-1] == sorted_gizmos[-1]:
        group.append(sorted_gizmos.pop())
    gizmo_groups.append(group)

sorted_gizmo_groups = sorted(gizmo_groups, key=len)
print(sorted_gizmo_groups[-1][0] * sorted_gizmo_groups[-2][0] * sorted_gizmo_groups[-3][0])

# part 2

print(sorted_gizmo_groups[0][0] * sorted_gizmo_groups[1][0] * sorted_gizmo_groups[2][0])
