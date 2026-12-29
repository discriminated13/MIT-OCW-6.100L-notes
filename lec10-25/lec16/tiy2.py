def in_list_of_lists (L, e) :
	"""
	L is a list of lists containing ints
	returns true if e is an element within the lists of L
	"""
	if len(L) == 1 :
		return e in L[0]
	elif e in L[0] :
		return True
	else :
		return in_list_of_lists(L[1:], e)


test = [[1,2], [3,4], [5,6,7]]
print(in_list_of_lists(test, 0))
print(in_list_of_lists(test, 3))
