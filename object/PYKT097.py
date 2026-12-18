while True:
	try:
		s = input().strip().lower()
		arr = s.split()
		arr[0] = arr[0][0].upper() + arr[0][1:]
		if arr[len(arr) - 1][len(arr[len(arr) - 1]) - 1] not in ".?!":
			arr.append(".")
		else:
			if len(arr[len(arr) - 1]) != 1:
				s = arr[len(arr) - 1]
				arr.pop(len(arr) - 1)
				arr.append(s[:len(s) - 1])
				arr.append(s[len(s) - 1])
		formated = ""
		for i in range(len(arr) - 1):
			formated += arr[i] + " "
		formated = formated.strip()
		formated += arr[len(arr) - 1]
		print(formated)
	except EOFError:
		break