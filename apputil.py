def ways(n):
    count = 0
    for nickels in range(n // 5 + 1):
        pennies = n - nickels * 5
        print((pennies, nickels))
        count += 1
    return count


import numpy as np


def lowest_score(names, scores):
    index = np.argmin(scores)
    return names[index]


def sort_names(names, scores):
    sorted_indices = np.argsort(scores)[::-1]
    return names[sorted_indices]
