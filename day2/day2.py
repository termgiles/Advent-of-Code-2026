program = open("input", 'r').read().strip()

# part 1
way_string = "roygbv"
way_length = 6

def d_next(current, next):
    next_index = way_string.index(next)
    current_index = way_string.index(current)

    if next_index - current_index > 0:
        return next_index - current_index
    else:
        return (6 - current_index + next_index)


total_distance = d_next('r', program[0])
program_length = len(program)
i = 0
while i < (program_length -1):
    total_distance += d_next(program[i], program[i + 1])
    i += 1

print(total_distance)

# part 2

# Assumes all colours are present in the program.
# Then it costs 6 per move, except for the transitions, which are 5 at worst.

total_moves = program_length * 6 - 5
print(total_moves)

