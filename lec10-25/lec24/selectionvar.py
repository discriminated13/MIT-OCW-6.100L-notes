def selection(l):
	"""
	l is a list
	returns sorted l
	"""
	s = 0
	si = 0
	for i in range(len(l)) :
		s = l[i]
		si = i
		for j in range(i, len(l) - 1) :
			if l[j] > l[j + 1] and l[j + 1] < s:
				s = l[j + 1]
				si = j + 1
#				print(s)
		if si == i :
			pass
		else :
			l[i], l[si] = l[si], l[i]
			print(l)

	return l

l = [8, 4, 3, 0, 1, 2, 13]
m = [8, 4, 1, 6, 5, 9, 2, 0]
print(selection(m))
