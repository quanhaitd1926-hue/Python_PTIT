n, m = map(int, input().split())
z = sorted(set(map(int, input().split())))
t = sorted(set(map(int, input().split())))

a = []
b = []

for x in z: a.append(x)
for x in t: b.append(x)

d = {}
for x in a:
	if x in d: d[x] += 1
	else: d[x] = 1
for x in b:
	if x in d: d[x] += 1
	else: d[x] = 1
for x, y in d.items():
	if y == 2: print(x, end=" ")
print()
for i in range(len(a)):
	check = True
	for j in range(len(b)):
		if a[i] == b[j]:
			check = False
			break
	if check: print(a[i], end=" ")
print()
for i in range(len(b)):
	check = True
	for j in range(len(a)):
		if b[i] == a[j]:
			check = False
			break
	if check: print(b[i], end=" ")