import sys

l, w, color = input().split()
l = int(l)
w = int(w)
if l <= 0 or w <= 0: print("INVALID")
else:
	print(f"{(l + w) * 2} {l * w} {color.capitalize()}")

sys.exit()
if __name__ == '__main__':
    arr = input().split()
    r = Rectangle(int(arr[0]), int(arr[1]), int(arr[2]))
    print('{} {} {}'.format(r.perimeter(), r.area(), r.color()))

