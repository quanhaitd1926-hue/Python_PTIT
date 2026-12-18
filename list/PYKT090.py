import sys

sys.stdin = open("CONTACT.in", "r")

email = []
my_set = set()
while True:
	try:
		s = input().lower().strip()
		if s not in my_set:
			email.append(s)
			my_set.add(s)
	except EOFError:
		break
for x in sorted(email):
	print(x)