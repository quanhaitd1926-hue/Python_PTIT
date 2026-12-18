n, m = map(int, input().split())
z = sorted(set(map(int, input().split())))
t = sorted(set(map(int, input().split())))
a = []
b = []
for x in z: a.append(x)
for x in t: b.append(x)
if len(a) != len(b): print("NO")
else:
	check = True
	for i in range(len(a)):
		if a[i] != b[i]:
			check = False
			break
	if check: print("YES")
	else: print("NO")