def multiplye(a, b) :
	"""
	a and b are ints
	returns a * b
	"""
	if b == 1 :
		return a
	else :
		return a + multiplye(a, b - 1)

print(multiplye(5, 10))
