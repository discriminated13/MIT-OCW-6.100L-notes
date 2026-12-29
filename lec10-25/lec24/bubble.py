def bubble(l) :
	"""
	l is a list
	sorts l
	"""
	flag = False
	while not flag :
		flag = True
		for i in range(len(l) - 1) :
			if l[i] > l[i + 1] :
				l[i], l[i + 1] = l[i + 1], l[i]
				print(l)
				flag = False
		print("")
	return l


l = [8, 4, 3, 0, 1, 13, 2]
a = [1, 2, 3, 4, 5, 6, 8, 9]
print(bubble(l))
