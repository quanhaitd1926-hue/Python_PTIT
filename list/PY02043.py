t = int(input())
for _ in range(t):
	s = input()
	n = input()
	cnt = 0
	l = 0
	while l + len(n) <= len(s):
		if s[l] != n[0]:
			l += 1
			continue
		x = s[l : l + len(n)]
		if x == n:
			l += len(n)
			cnt += 1
		else: l += 1
	print(cnt)