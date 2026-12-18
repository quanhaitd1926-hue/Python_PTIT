n, m = map(int, input().split())
a = []
for i in range(n):
	row = list(map(int, input().split()))
	a.append(row)
my_set = set()
l = 1
c = 2
for i in range(abs(n - m)):
	if n > m:
		my_set.add(l - 1)
		l += 2
	elif m > n:
		my_set.add(c - 1)
		c += 2
if n > m:
	for i in range(n):
		for j in range(m):
			if i in my_set: continue
			else: print(a[i][j], end=" ")
		if i not in my_set: print()
elif n < m:
	for i in range(n):
		for j in range(m):
			if j in my_set: continue
			else: print(a[i][j], end=" ")
		print()
else:
	for i in range(n):
		for j in range(m):
			print(a[i][j], end=" ")
		print()