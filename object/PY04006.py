import sys
from math import sqrt, pow

data = sys.stdin.read().split()

t = int(data[0])
l = list(map(float, data[1:]))

def dis(a, b):
    return sqrt(pow(a[0]-b[0], 2) + pow(a[1]-b[1], 2))

i = 0
for _ in range(t):
    a = dis([l[i], l[i+1]], [l[i+2], l[i+3]])
    b = dis([l[i+2], l[i+3]], [l[i+4], l[i+5]])
    c = dis([l[i+4], l[i+5]], [l[i], l[i+1]])

    i += 6

    if max([a, b, c]) * 2 >= a + b + c:
        print('INVALID')
    else:
        s = sqrt((a+b+c)*(a+b-c)*(a-b+c)*(-a+b+c))/4
        print(f'{s:.2f}')