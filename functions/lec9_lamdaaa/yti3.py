def sum_and_prod (L) :
	"""
	L is a list of nums
	return a tuple whrere the first is the sum
	second is the prod
	"""
	sum = 0
	prod = 1

	for i in L :
		sum = sum + i
		prod = prod * i

	return (sum, prod)


print(sum_and_prod ([1,2,3,4,13]))
