import numpy as np


def smallest_permutation(n: int) -> int:
    digits = list(str(n))
    digits.sort()  # sort digits in ascending order

    # avoid leading zeros
    if digits[0] == '0':
        for i in range(1, len(digits)):
            if digits[i] != '0':
                digits[0], digits[i] = digits[i], digits[0]
                break

    return int("".join(digits))


if __name__ == "__main__":
    cubes = {}

    for num in range (1, 10000):
        perm = smallest_permutation(num**3)
        if perm in cubes.keys():
            cubes[perm].append(num)
        else:
            cubes[perm] = [num]

    smallest_cube = np.Inf
    nums = []

    for cube in cubes.keys():
        if len(cubes[cube]) >= 5:
            cubes[cube].sort()
            smallest = cubes[cube][0]**3
            if smallest < smallest_cube:
                smallest_cube = smallest
                nums = cubes[cube]

    print(smallest_cube, nums)