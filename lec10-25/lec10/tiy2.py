def remove_elem (L, e) :
	"""
	L is a list
	returns a new list with elements in the same order of L but without any elements == e
	"""
	l = []

	for i in L :
		if i != e :
			l.append(i)

	return l


M = [1,2,2,2,3,4,5,2]
print(remove_elem(M, 2))
