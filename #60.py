import itertools
from math import sqrt

import numpy as np
from tqdm import tqdm

if __name__ == "__main__":
    primes = [3]
    for n in tqdm(range(5, 100000000, 2)):
        is_prime = True
        i = 0
        while i <= len(primes) and primes[i] <= sqrt(n):
            if n % primes[i] == 0:
                is_prime = False
                break
            i += 1

        if is_prime:
            primes.append(n)

    primes = set(primes[1:])
    smallest_sum = np.Inf

    valid_groups = [{p} for p in primes if p <= 500000]

    for _ in range(4):
        new_valid = []
        for i in tqdm(list(valid_groups)[:int(len(valid_groups))]):
            for j in valid_groups:
                is_valid = True
                pair = (i, j)
                if len(pair[0].intersection(pair[1])) == len(pair[0]) - 1:
                    extended_set = pair[0].copy()
                    extended_set.update(pair[1])
                    for p in itertools.combinations(extended_set, 2):
                        if int(str(p[0]) + str(p[1])) not in primes or int(str(p[1]) + str(p[0])) not in primes:
                            is_valid = False
                            break

                    if is_valid:
                        if extended_set not in new_valid:
                            new_valid.append(extended_set)

        valid_groups = new_valid
        print(len(list(valid_groups)[0]))

    print(valid_groups)
    print(min([sum(g) for g in valid_groups]))
