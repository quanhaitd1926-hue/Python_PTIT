n = int(input())
a = []
for i in range(n):
	row = list(map(int, input().split()))
	a.append(row)
k = int(input())
up = 0
down = 0
for i in range(n):
	for j in range(n):
		if j < n - i - 1:
			up += a[i][j]
		if j > n - i - 1:
			down += a[i][j]
balence = abs(up - down)
if balence <= k:
	print("YES")
else: print("NO")
print(balence)