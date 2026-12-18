from functools import cmp_to_key
import sys

input = sys.stdin.readline

l = []
t = int(input())
for _ in range(t):
	arr = list(input())
	for i in range(len(arr)):
		if not arr[i].isdigit():
			arr[i] = " "
	s = "".join(arr).strip()
	tmp = map(int, s.split())
	l.extend(tmp)
l.sort()
for x in l:
	print(x)