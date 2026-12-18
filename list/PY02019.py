def ucln(a, b):
    if b == 0: return a
    return ucln(b, a % b)

n = int(input())
arr = list(map(int, input().split()))
arr.sort()
for i in range(n):
    for j in range(i + 1, n):
        if ucln(arr[i], arr[j]) == 1:
            print(f"{arr[i]} {arr[j]}")