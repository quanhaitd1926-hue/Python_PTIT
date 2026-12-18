n = int(input())
arr = list(map(float, input().split()))
arr.sort()
l = 0
r = len(arr) - 1
for i in range(n - 1):
    if arr[i] == arr[i + 1]: l += 1
    else: break
for i in range(n - 1, 1, -1):
    if arr[i] == arr[i - 1]: r -= 1
    else: break
total = 0
for i in range(l + 1, r):
    total += arr[i]
print(f"{total / (r - l - 1):.2f}")