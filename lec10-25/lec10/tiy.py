def make_ordered_list (n) :
	"""
	n is an integer +ve
	output a list of numbers [0,n]
	"""
	L = []

	for i in range(n + 1) :
		L.append(i)

	return L


print(make_ordered_list(10))
