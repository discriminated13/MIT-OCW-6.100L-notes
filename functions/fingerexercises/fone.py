def eval_quadratic (a, b, c, x) :
	"""
	a, b, c: are the coefficients for a quadratic eqn
	x: is the value to be put in 
	output: a(x)^2 + b(x) + c
	"""
	return (a * (x ** 2) + b * (x) + c)


print(eval_quadratic(2, 3, 4, 5))
