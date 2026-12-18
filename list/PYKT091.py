import sys

sys.stdin = open("VANBAN.in", "r")

def isPalindrone(s):
	if s != s[::-1]: return False
	return True

d = {}
for line in sys.stdin:
	arr = line.strip().split()
	for x in arr:
		if isPalindrone(x):
			if x in d:
				d[x] += 1
			else: d[x] = 1
max_len = -1
for k in d.keys():
	if len(k) > max_len:
		max_len = len(k)
for k, v in d.items():
	if len(k) == max_len:
		print(k, v)