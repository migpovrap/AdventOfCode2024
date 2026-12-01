def has_repeated_pattern(number, allow_variable_pattern_length):
    s = str(number)
    max_k = len(s) + 1 if allow_variable_pattern_length else 3
    for k in range(2, max_k):
        if len(s) % k == 0:
            part_len = len(s) // k
            pattern = s[:part_len]
            if all(s[i:i+part_len] == pattern for i in range(0, len(s), part_len)):
                return True
    return False

def compute_sums_for_ranges(range_strings):
    sum_part1 = 0
    sum_part2 = 0
    for range_str in range_strings:
        start_str, end_str = range_str.split('-')
        start = int(start_str)
        end = int(end_str)
        for n in range(start, end + 1):
            if has_repeated_pattern(n, False):
                sum_part1 += n
            if has_repeated_pattern(n, True):
                sum_part2 += n
    return sum_part1, sum_part2

def main(filename):
    with open(filename) as f:
        data = f.read()
    range_strings = data.strip().split(',')
    part1_sum, part2_sum = compute_sums_for_ranges(range_strings)
    print(part1_sum)
    print(part2_sum)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} input.in")
    else:
        main(sys.argv[1])
