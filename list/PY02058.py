n, m = map(int, input().split())
a = []
for i in range(n):
	row = list(map(int, input().split()))
	a.append(row)
max_value = -1
min_value = 10001
for i in range(n):
	for j in range(m):
		if a[i][j] < min_value: min_value = a[i][j]
		if a[i][j] > max_value: max_value = a[i][j]
x = max_value - min_value
check = False
for i in range(n):
	for j in range(m):
		if x == a[i][j]:
			check = True
if not check: print("NOT FOUND")
else:
	print(x)
	for i in range(n):
		for j in range(m):
			if x == a[i][j]:
				check = True
				print(f"Vi tri [{i}][{j}]")