def two_quadratics (a1, b1, c1, x1, a2, b2, c2, x2) :
	"""
	a1, b1, c1 are the coefficients for a quadratic f(x) where we need f(x1)
	a2, b2, c2 are the coefficients for a quadratic f(y) where we need f(x2)
	output: f(x1) + f(x2)
	"""
	solone = a1 * (x1 ** 2) + b1 * (x1) + c1
	soltwo = a2 * (x2 ** 2) + b2 * (x2) + c2
	
	return solone + soltwo


print(two_quadratics(2, 3, 4, 2, 3, 2, 1, 3))
