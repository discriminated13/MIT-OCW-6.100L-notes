def insertion(l) :
	"""
	l is a list
	returns sorted l
	"""
	k = 1
	c = 0
	for i in range(len(l)) :
#		print(l)
		if k < len(l) :
			c = 0
			if l[i] > l[k] :
				c = k
				for j in range(k - 1, -1, -1) :
#					c = k
					if l[c] < l[j] :
						l[j], l[c] = l[c], l[j]
						c = c - 1
					#	print(c, l[c])

				k = k + 1
			else :
				k = k + 1

	return l

l = [5, 2, 4, 6, 1, 3]
print(insertion(l))
