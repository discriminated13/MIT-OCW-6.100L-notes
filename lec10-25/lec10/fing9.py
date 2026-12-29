def dot_product (tA, tB) :
	"""
	tA, tB is tuple of numbers of same len
	returns a tuple where first ele is the len of tuples and other is the sum of the pairwise prods of the tA and tB
	"""
	z = 0

	for i in range(len(tA)) :
		z = z + (tA[i] * tB[i])

	t = (len(tA), z)

	return t

tA = (1,2,3)
tB = (4,5,6)
print(dot_product(tA, tB))
