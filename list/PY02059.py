import math

def isPrime(n):
	for i in range(2, int(math.sqrt(n)) + 1):
		if n % i == 0: return False
	return n > 1

n, m = map(int, input().split())
a = []
for i in range(n):
	row = list(map(int, input().split()))
	a.append(row)
max_value = -1
for i in range(n):
	for j in range(m):
		if isPrime(a[i][j]) and max_value < a[i][j]: max_value = a[i][j]
if max_value == -1: print("NOT FOUND")
else:
	print(max_value)
	for i in range(n):
		for j in range(m):
			if max_value == a[i][j]:
				print(f"Vi tri [{i}][{j}]")