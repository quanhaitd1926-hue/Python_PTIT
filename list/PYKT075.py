import sys

sys.stdin = open("SOTAY.txt", "r")
sys.stdout = open("DIENTHOAI.txt", "w")

date = ""
db = []
d = []
for line in sys.stdin:
	db.append(line.strip())

i = 0
while i < len(db):
	if db[i][:4] == "Ngay":
		date = db[i][5:]
		i += 1
	else:
		name = db[i]
		phone = db[i + 1]
		d.append([name, phone, date])
		i += 2
for name, phone, date in d:
	print(f"{name}: {phone} {date}")