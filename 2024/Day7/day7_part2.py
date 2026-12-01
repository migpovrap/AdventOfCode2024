import sys
from itertools import product
import operator

def getinput():
    input_data = sys.stdin.read().strip().split('\n')
    data = {}
    for input_line in input_data:
        res, nums = input_line.strip().split(':')
        data[res] = nums.strip().split()
    return data

def main():
    data = getinput()
    operator_map = {'+': operator.add, '*': operator.mul, '||': operator.concat}
    correct_keys = []
    for item in data.items():
        nums_list = item[1]
        res = item[0]
        for ops in product(['+', '*', '||'], repeat=len(nums_list) - 1):
            result = int(nums_list[0])
            expression = nums_list[0]
            for num, op in zip(nums_list[1:], ops):
                if op in ['+', '*']:
                    result = operator_map[op](result, int(num))
                else:
                    result = int(operator_map[op](str(result), num))
                expression += f'{op}{num}'
            if result == int(res):
                correct_keys.append(res)
                break
    calibration = 0
    for key in correct_keys:
        print(f'The equation {key}: {data[key]} can be made true.')
        calibration += int(key)
    print(f'The total calibration result is {calibration}')


if __name__ == '__main__':
    main()

