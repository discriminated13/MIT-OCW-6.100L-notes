def to_power(n, p) :
	"""
	n and p are ints
	returns n ** p
	"""
	if p >= 0 :
		if p == 0 :
			return 1
		elif p == 1 :
			return n
		else :
			return n * to_power(n, p-1)


print(to_power(2,5))
