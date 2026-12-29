def selection(l) :
	"""
	l is a list
	returns sorted l
	"""
	for i in range(len(l)) :
		for j in range(i, len(l) - 1) :
			if l[i] > l[j + 1] :
				l[i], l[j + 1] = l[j + 1], l[i]
				print(l)
		print("")

	return l

l = [8, 4, 3, 0, 1, 13, 2]
print(selection(l))
