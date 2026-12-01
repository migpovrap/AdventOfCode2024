import math

def main(filename):
    with open(filename) as f:
        data_raw = f.read()
    data = [int(x) for x in data_raw.strip().splitlines()]
    data_dic = {}
    for number in data:
        if number in data_dic:
            data_dic[number] += 1
        else:
            data_dic[number] = 1
    # Three most common ids (descending order of values of the keys)
    most_common_ids = dict(sorted(data_dic.items(), key=lambda item: item[1], reverse=True))
    # Three least common ids (ascending order of values of the keys)
    least_common_ids = dict(sorted(data_dic.items(), key=lambda item: item[1], reverse=False))

    result1 = math.prod(list(most_common_ids)[:3])
    result2 = math.prod(list(least_common_ids)[:3])
    print(result1, result2)

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} input.in")
    else:
        main(sys.argv[1])
