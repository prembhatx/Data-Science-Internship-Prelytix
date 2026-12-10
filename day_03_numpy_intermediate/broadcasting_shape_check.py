# testing broadcasting shapes with np.broadcast_shapes
import numpy as np

pairs = [
    ((3, 1), (4,)),
    ((5, 4), (4,)),
    ((5, 4), (5,)),
    ((5, 4), (5, 1)),
    ((3,), (3, 1)),
    ((2, 3, 4), (3, 1)),
    ((2, 3), (2,))
]

preds = [(3, 4), (5, 4), "error", (5, 4), (3, 3), (2, 3, 4), "error"]

score = 0
for (s1, s2), p in zip(pairs, preds):
    try:
        ans = np.broadcast_shapes(s1, s2)
    except ValueError:
        ans = "error"
    print(f"{s1} & {s2} -> {ans} (expected {p})")
    if ans == p:
        score += 1

print(f"Got {score} out of {len(pairs)} right")
