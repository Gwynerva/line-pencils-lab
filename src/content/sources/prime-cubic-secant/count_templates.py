# SPDX-License-Identifier: MIT
"""Exact counts in the stated prime cubic-secant template class; not all c(n)."""
import argparse
import json
from math import isqrt


def prime(m):
    return m>=2 and all(m%d for d in range(2,isqrt(m)+1))


def count_one(n,m):
    if m<=54 or not prime(m):raise ValueError('m must be a prime greater than54')
    seed=(m-1)*(m-2)//6
    if n<seed:return 0
    limit=n-seed+1; dp=[1]+[0]*limit
    for part in range(1,min(m,limit)+1):
        for j in range(part,limit+1):dp[j]+=dp[j-part]
    return sum(dp[1:])


def count(n):
    if n<0:raise ValueError('n must be nonnegative')
    return sum(count_one(n,m) for m in range(59,isqrt(6*n)+4) if prime(m) and (m-1)*(m-2)//6<=n)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('n',type=int);a=parser.parse_args()
    print(json.dumps({'n':str(a.n),'prime_cubic_secant_subclass_count':str(count(a.n)),'scope':'Exact specified template count, not the full c(n).'}))
