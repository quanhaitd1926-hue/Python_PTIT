from decimal import *
from functools import cmp_to_key

class Student:
	def __init__(self, id, name):
		self.id = "HS" + f"{id:02d}"
		self.name = name

	def cal(self, s):
		arr = list(map(Decimal, s.split()))
		totalScore = arr[0] * 2 + arr[1] * 2
		for i in range(2, len(arr)):
			totalScore += arr[i]
		self.score = (totalScore / 12).quantize(Decimal("0.1"), ROUND_HALF_UP)

	def status(self):
		x = self.score
		if x >= 9: return "XUAT SAC"
		elif x >= 8: return "GIOI"
		elif x >= 7: return "KHA"
		elif x >= 5: return "TB"
		else: return "YEU"

	def __str__(self):
		return "{} {} {:.1f} {}".format(self.id, self.name, self.score, self.status())

def cmp(a, b):
	if a.score > b.score: return -1
	else: return 1

n = int(input())
listStudents = []
for i in range(n):
	name = input().strip()
	stu = Student(i + 1, name)
	s = input()
	stu.cal(s)
	listStudents.append(stu)
listStudents.sort(key=cmp_to_key(cmp))
for s in listStudents:
	print(s)