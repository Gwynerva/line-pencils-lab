"""Verify the two trigonometric certificates using the sequence tables."""
from fractions import Fraction as Q
from pathlib import Path
import json
import re

def prefix(sequence, last):
    path = Path(__file__).resolve().parents[2] / "sequences" / sequence / "index.md"
    rows = json.loads(re.search(r"^values: (.*)$", path.read_text("utf-8"), re.M)[1])
    return [1] + [int(row.get("exact", row.get("lower"))) for row in rows[:last]]

def log_coefficients(a):
    v = [Q(0)]
    for j in range(1, len(a)):
        v.append(a[j] - sum(i*v[i]*a[j-i] for i in range(1,j))/Q(j))
    return v

r = Q(9,10)
v = log_coefficients(prefix("b",19))
freq = [0,1,2,17,18,19]
assert sum(v[j-i]*r**(j-i) for i in freq for j in freq if i<j)/6 > 599
a = prefix("c",20)
v = log_coefficients(a)
weights = list(map(Q, ["0.25","0.4","0.6","0.9","1.3","1.8","2.6"]))
upper = [r**j * sum(a[i]*v[j-i] for i in range(5)) for j in range(14,21)]
assert all(x > y for x,y in zip(upper,[182,278,422,611,880,1231,1686]))
norm = sum((a[i]*r**i)**2 for i in range(5)) + sum(x*x for x in weights)
assert min(v[1:7]) > 0 and norm < Q("21.55")
assert sum(x*y for x,y in zip(upper,weights))/norm > 403
print("Both interior-zero certificates verified.")
