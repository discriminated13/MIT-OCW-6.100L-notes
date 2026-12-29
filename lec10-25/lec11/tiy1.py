def remove_all (L, e) :
	"""
	L is a list and mutates list to remove all the elements in L that are eql to e
	"""

	l = []
	for i in range(len(L)) :
		if L[i] != e :
			l.append(L[i])

	L.clear()
	for i in range(len(l)) :
		L.append(l[i])


L = [1,3,2,8,2,13]
remove_all(L, 2)

print(L)
