from functools import cmp_to_key
import sys

input = sys.stdin.readline

def calSum(n):
	total = 0
	while n != 0:
		total += n % 10
		n //= 10
	return total

def compare(a, b):
	if(calSum(a) != calSum(b)):
		if calSum(a) < calSum(b): return -1
		else:
			return 1
	else:
		if a < b: return -1
		else: return 1
	
t = int(input())
for _ in range(t):
	n = int(input())
	a = list(map(int, input().split()))
	a.sort(key=cmp_to_key(compare))
	for x in a:
		print(x, end=" ")
	print()