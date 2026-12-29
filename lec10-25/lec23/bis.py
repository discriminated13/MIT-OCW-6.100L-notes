def brute(l, e) :
	for i in l :
		if i == e :
			return True
	return False

def bisect_search (l, e) :
	"""
	l is a list of ints
	e is the element to find for
	"""
#	print(l)
	if len(l) == 0 :
		return False
	elif len(l) == 1 :
		return l[0] == e
	else :
		h = len(l) // 2
		if l[h] > e :
			return bisect_search(l[:h], e)
		elif l[h] < e :
			return bisect_search(l[h:], e)
		else :
			return l[h] == e


def helper(l, e, low, high) :
	"""
	l is the list
	e is what we are searching for
	low and high is index
	"""
	mid = (low + high) // 2
#	print(l[mid])
	if low == high :
		return l[low] == e
	elif l[mid] == e :
		return True
	elif l[low] == e :
		return True
	elif l[high] == e :
		return True
	elif l[low + 1] == l[mid] and l[high - 1] == l[mid] :
		return l[mid] == e
	else :
		if l[mid] > e :
#			print(l[:mid])
			return helper(l, e, low, mid - 1)
		elif l[mid] < e :
#			print(l[mid:])
			return helper(l, e, mid, high)
		else :
			return l[mid] == e

def eff_bisec_search(l, e) :
	return helper(l, e, 0, (len(l) - 1))

l = list(range(1, 100000001))
#l = [1, 2, 3, 4, 5,6, 7, 8]
e = 220042
#print(bisect_search(l, e))
print(eff_bisec_search(l, e))
#print(brute(l, e))
