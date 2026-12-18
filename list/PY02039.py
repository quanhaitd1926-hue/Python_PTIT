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
		if i != j and i < j:
			up += a[i][j]
		if i != j and i > j:
			down += a[i][j]
balence = abs(up - down)
if balence <= k:
	print("YES")
else: print("NO")
print(balence)