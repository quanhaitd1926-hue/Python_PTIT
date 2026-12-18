import math

def isPrime(n):
	if n <= 1: return False
	for i in range(2, int(math.sqrt(n)) + 1):
		if n % i == 0: return False
	return True

n = int(input())
arr = list(map(int, input().split()))
dic = {}
for i in range(n):
	if isPrime(arr[i]):
		if arr[i] in dic:
			dic[arr[i]] += 1
		else: dic[arr[i]] = 1
for x, y in dic.items():
	print(f"{x} {y}")