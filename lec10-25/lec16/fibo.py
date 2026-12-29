def fibo (n) :
	"""
	n is an int
	returns fibonacci series of n
	"""
	if n == 1 :
		return 1
	elif n == 0 :
		return 0
	else :
#		print(fibo(n-1) + fibo(n-2))
		return fibo(n-1) + fibo(n-2)

print(fibo(33))
