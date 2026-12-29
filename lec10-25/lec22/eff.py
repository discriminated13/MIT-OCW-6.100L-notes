def brute_find(l, n) :
	"""
	l is a list of ints
	returns of n is in list and if yes then where
	"""
	flag = False
	steps = 0
	for i in l :
	#	print(i)
		steps = steps + 1
		if i == n :
#			print(steps)
			flag = True
			break
	print(steps)
	return flag

def bisection_search (l, n) :
	"""
	l is a list of ints
	returns if n is in l
	"""
	flag = False
	steps = 0
	s = len(l)
	low = 0
	high = s
	g = (low + high) // 2

	while high - low > 1 :
		if l[g] < n :
			low = g
		elif l[g] > n :
			high = g
		else :
			flag = True
			break
		g = (low + high) // 2
		steps = steps + 1
		print(g, high, low)
	
	print(steps)

	return flag


l = list(range(100000000))
#print(brute_find(l, 40000))
#print(bisection_search(l, 40000))
#print(l[0])
print(40000 in l)
