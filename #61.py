import itertools

from tqdm import tqdm


def is_cyclic(nums):
    for i in range(len(nums) -1):
        if nums[i][-2:] != nums[i+1][:2]:
            return False
    return nums[-1][-2:] == nums[0][:2]

def canonical_cycle(perm):
    """Return the canonical rotation of a permutation (lexicographically smallest rotation)."""
    n = len(perm)
    rotations = [tuple(perm[i:] + perm[:i]) for i in range(n)]
    return min(rotations)

def unique_cycles(elements):
    perms = itertools.permutations(elements)
    seen = set()
    unique = []
    for p in perms:
        canon = canonical_cycle(list(p))
        if canon not in seen:
            seen.add(canon)
            unique.append(p)
    return unique

if __name__ == "__main__":
    funcs = [
        lambda x: x*(x+1)//2,
        lambda x: x**2,
        lambda x: x*(3*x-1)//2,
        lambda x: x*(2*x-1),
        lambda x: x*(5*x-3)//2,
        lambda x: x*(3*x-2)
    ]
    sets = [set() for _ in range(6)]

    for i, func in enumerate(funcs):
        n = 1
        while func(n) <= 9999:
            if func(n) >= 1000:
                sets[i].add(str(func(n)))
            n += 1


    for perm_set in itertools.permutations(sets):
        for num0 in perm_set[0]:
            for num1 in perm_set[1]:
                if num0[-2:] == num1[:2]:
                    for num2 in perm_set[2]:
                        if num1[-2:] == num2[:2]:
                            for num3 in perm_set[3]:
                                if num2[-2:] == num3[:2]:
                                    for num4 in perm_set[4]:
                                        if num3[-2:] == num4[:2]:
                                            for num5 in perm_set[5]:
                                                if num4[-2:] == num5[:2] and num5[-2:] == num0[:2]:
                                                    print(num0, num1, num2, num3, num4, num5)
                                                    print(sum([int(x) for x in (num0, num1, num2, num3, num4, num5)]))


