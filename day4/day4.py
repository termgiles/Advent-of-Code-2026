input = open("input", 'r').read().strip()

# part 1
# Without tidy_up the bfs scales horribly
input_1 = input.split('\n')

def test_match(repeating_unit, barcode) -> bool:
    while len(repeating_unit) < len(barcode):
        repeating_unit += repeating_unit
    for i, c in enumerate(barcode):
        if c != '?' and c != repeating_unit[i]:
            return False
    return True


def augment(candidates, colours) -> list(str):
    new_candidates = []
    for candidate in candidates:
        for colour in colours:
            new_candidates.append(candidate + colour)
    return new_candidates


def permutate(start, colours) -> list(str):
    candidates = [start]
    repeat = 1
    while repeat:
        new_candidates = []
        for candidate in candidates:
            if '?' not in candidate:
                repeat -= 1
                if not repeat:
                    break
            else:
                for colour in colours:
                    new_candidates.append(candidate.replace('?', colour, 1))
                    repeat += 1
        if new_candidates:
            candidates = new_candidates
            repeat -=1
    return candidates


def tidy_up(candidates, barcode) -> list(str):
    new_candidates = [_ for _ in candidates]
    for candidate in candidates:
        for i, c in enumerate(candidate):
            if barcode[i] not in ('?',c):
                new_candidates.remove(candidate)
    return new_candidates


def find_unique_colours(barcode) -> str:
    unique_colours = ""
    for colour in barcode:
        if colour == '?':
            continue
        if colour in unique_colours:
            continue
        unique_colours += colour
    return unique_colours
                

def find_repeating_unit(barcode) -> str:
    unique_colours = find_unique_colours(barcode)
    if not unique_colours:
        return 'r'
    if len(unique_colours) == 1:
        return unique_colours
    if test_match(unique_colours, barcode):
        return unique_colours
    default_start = barcode.split('?')[0]
    if default_start:
        if test_match(default_start, barcode):
           return default_start
    candidate_repeating_units = permutate(barcode[:len(unique_colours)], unique_colours)
    additions = 0
    while additions < len(barcode):
        for candidate in candidate_repeating_units:
            if test_match(candidate, barcode):
                return candidate
        new_candidate_repeating_units = augment(candidate_repeating_units, unique_colours)
        candidate_repeating_units = tidy_up(new_candidate_repeating_units, barcode)
        additions += 1

total_cost = 0
for barcode in input_1:
    repeating_unit = find_repeating_unit(barcode)
    total_cost += len(repeating_unit)

print(total_cost)

# part 2
# now the process of checking becomes egregious, but given the question is based on compression, there might be a nicer way...
input_2 = "".join(input_1)

min_compression_length = 6
unseen = "roygbv"
seen = ""

for c in input:
    if c in seen and c != '?':
        min_compression_length += 1
    else:
        unseen = unseen.replace(c, "")
        seen += c
        if not unseen:
            break

def compress(barcode, compression_length):
    candidate_repeating_unit = barcode[:compression_length]
    offset = 1
    while '?' in candidate_repeating_unit:
        block_end = compression_length * (1 + offset)

        if block_end >= len(barcode):
            if block_end >= len(barcode) + compression_length:
                break
            else:                                               # ... not nice
                new_candidate = ""
                excess = block_end - len(barcode)
                remaining = compression_length - excess
                for i, c in enumerate(barcode[-remaining:]):
                    if candidate_repeating_unit[i] == '?' and c != '?':
                        new_candidate += c
                    else:
                        new_candidate += candidate_repeating_unit[i]
                return new_candidate + candidate_repeating_unit[-excess:]

        new_candidate = ""
        for i, c in enumerate(barcode[compression_length * offset: block_end]):
            if candidate_repeating_unit[i] == '?' and c != '?':
                new_candidate += c
            else:
                new_candidate += candidate_repeating_unit[i]
        candidate_repeating_unit = new_candidate
        offset += 1
    return candidate_repeating_unit


def compress_long_barcode(barcode, compression_length):
    candidate_repeating_unit = compress(barcode, compression_length)
    a_match = test_match(candidate_repeating_unit, barcode)

    while not a_match:
        compression_length += 1
        candidate_repeating_unit = compress(barcode, compression_length)
        a_match = test_match(candidate_repeating_unit, barcode)
    return candidate_repeating_unit


repeating_unit = compress_long_barcode(input_2, min_compression_length)
print(len(repeating_unit))
