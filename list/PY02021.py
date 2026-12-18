import sys
from collections import Counter

input = sys.stdin.readline

t = int(input())

for _ in range(0, t):
    n, m, k = map(int, input().split())

    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    c = list(map(int, input().split()))

    # giao = sorted((Counter(a) & Counter(b) & Counter(c)).element())
    giao = sorted((Counter(a) & Counter(b) & Counter(c)).elements())

    if len(giao) == 0:
        print("NO")
    else:
        print(*giao)