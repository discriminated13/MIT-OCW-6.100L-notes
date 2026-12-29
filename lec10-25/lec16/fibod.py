def efib (n, d) :
	"""
	n is an int and d is a dictionary
	returns fibonacci series of n
	"""
	if n in d :
		return d[n]
	else :
		ans = efib(n-1, d) + efib(n-2, d)
		d[n] = ans
		print(len(d))
		return ans

d = {0 : 0, 1 : 1}
print(efib(33, d))
