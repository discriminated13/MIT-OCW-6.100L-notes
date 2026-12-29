def flatten (L) :
	"""
	L is a list of lists
	returns L as a flattened list
	"""
	if len(L) == 1 :
		return L[0]
	else :
		return L[0] + flatten(L[1:])


l = [[1,2], [3, 4], [5,6], [7, 8, 9]]
print(flatten(l))
