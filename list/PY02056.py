def isPalindrome(n):
	tmp = n
	x = 0
	while tmp != 0:
		x = x * 10 + tmp % 10
		tmp //= 10
	if x != n: return False
	return True

n, m = map(int, input().split())
a = []
for i in range(n):
	row = list(map(int, input().split()))
	a.append(row)
max_value = -1
for i in range(n):
	for j in range(m):
		if a[i][j] // 10 == 0: continue
		elif isPalindrome(a[i][j]) and max_value < a[i][j]: max_value = a[i][j]
if max_value == -1: print("NOT FOUND")
else:
	print(max_value)
	for i in range(n):
		for j in range(m):
			if max_value == a[i][j]:
				print(f"Vi tri [{i}][{j}]")