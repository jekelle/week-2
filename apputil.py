import numpy as np

def ways(n):
    n = int(n)
    if n < 0:
        return 0
    return n // 5 + 1

def lowest_score(names, scores):
    names = np.asarray(names)
    scores = np.asarray(scores)
    return names[np.argmin(scores)]

def sort_names(names, scores):
    names = np.asarray(names)
    scores = np.asarray(scores)
    return names[np.argsort(scores)[::-1]].tolist()
