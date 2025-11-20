import numpy as np

def isSafe(levels):
    diffs = np.diff(levels)
    isInc = all(d > 0 for d in diffs)
    isDec = all(d < 0 for d in diffs)
    steps = all(1 <= abs(d) <= 3 for d in diffs)
    return (isInc or isDec) and steps

with open("input.txt") as f:
    reports = [[int(x) for x in line.split()] for line in f if line.strip()]
print(sum(isSafe(r) for r in reports))