with open("input", 'r') as f:
    input = f.read().strip().split(' ')

# part 1
def octal(denary: int) -> int:
    order = 0
    while (denary - 7 * 8 ** order) > 0:
        order += 1

    output = ""
    remainder = denary
    while(remainder > 0 or order >= 0):
        quotient = int(remainder / 8 ** order)
        remainder = remainder - quotient * 8 ** order
        order -= 1
        output += str(quotient)

    return int(output)


def interperet(instruction: str, argument: str) -> int:
    if not instruction:
        return int(argument)
    if instruction.isdigit():
        return int(argument + instruction)

    op_chars = ''.join([c for c in instruction if not c.isdigit()])

    if op_chars == '*':
        return int(argument) * int(instruction[1:])
    if op_chars == '/':
        return int(int(argument) / int(instruction[1:]))
    if op_chars == "->":
        old, new = instruction.split("->")
        return int(''.join([new if c == old else c for c in argument]))
    if op_chars == "oct":
        return octal(int(argument))
    if op_chars == "bksp":
        if len(argument) <= 1:
            return 0
        return int(argument[:-1])

def build_permutations(instructions, current_len, max_len, permutations):
    if current_len == max_len:
        return permutations
    new_members = []
    for member in permutations:
        if len(member) == current_len:
            new_members += [member + [inst] for inst in instructions]
    permutations += new_members
    return build_permutations(instructions, current_len + 1, max_len, permutations)

all_sequences = build_permutations([inst[1:-1] for inst in input], 0, 3, [[]])

reachable_numbers = set()
for sequence in all_sequences:
    result = 0
    for instruction in sequence:
        result = interperet(instruction, str(result))
        reachable_numbers.add(result)

print(sum(reachable_numbers))

# part 2
seen_numbers = set()

def find_next_number(current_number, instructions):
    next_numbers = [current_number]
    seen_numbers.update(next_numbers)

    while next_numbers:
        new_numbers = []
        for num in next_numbers:
            new_numbers += [interperet(str(instruction), str(num)) for instruction in instructions]
        next_numbers = new_numbers
        next_numbers = [num for num in next_numbers if (num < 10000 and num not in seen_numbers)]
        seen_numbers.update(next_numbers)

find_next_number(0, [inst[1:-1] for inst in input])
print(sum(seen_numbers))

