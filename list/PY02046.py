import math

def isPrime(n):
	for i in range(2, int(math.sqrt(n)) + 1):
		if n % i == 0: return False
	return n > 1

m = int(input())
arr = list(map(int, input().split()))
a = []
my_set = set()
for i in range(m):
	if arr[i] not in my_set:
		a.append(arr[i])
		my_set.add(arr[i])
cnt = 0
n = len(a)
for i in range(n):
	s1 = 0
	s2 = 0
	for j in range(0, i + 1):
		s1 += a[j]
	for j in range(i + 1, n):
		s2 += a[j]
	if isPrime(s1) and isPrime(s2):
		print(i)
		break
	cnt += 1
if cnt >= n: print("NOT FOUND")