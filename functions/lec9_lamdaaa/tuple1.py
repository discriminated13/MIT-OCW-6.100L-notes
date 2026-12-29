def quo_and_rem (x, y) :
	"""
	Input x and y as ints
	outputs x / y's quotient and remainder in a tuple
	"""
	q = x // y
	r = x % y

	return (q, r)


print(quo_and_rem (10, 5))

print(quo_and_rem (10, 3))

print(quo_and_rem (100, 30))

x = type(quo_and_rem (100, 3))

print(x)

(q, r) = quo_and_rem(100,30)

y = quo_and_rem(100,30)

print(q)
print(r)

print(y[0])
print("ffff: ",y[1])
