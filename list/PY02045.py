n = input()
while len(n) > 1:
	offset = len(n) // 2
	a = n[:offset]
	b = n[offset:]
	n = str(int(a) + int(b))
	print(n)