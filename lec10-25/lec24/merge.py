def merge(l) :
	"""
	l is a list
	returns sorted l
	"""
	low = 0
	high = len(l)
	mid = (high + low) // 2
#	d = {}
	if len(l) == 0 :
		return l
	elif len(l) == 1 :
		return l
	else :
		left = merge(l[:mid])
		right = merge(l[mid:])
		i = 0
		j = 0
		r = []
		print("left:", left)
		print("right:", right)
		print("")
		while i < len(left) and j < len(right) :
			if left[i] < right[j] :
				r.append(left[i])
				i = i + 1
#				print("r:", r)
			else :
				r.append(right[j])
				j = j + 1
#				print("r:", r)
		while i < len(left) :
			r.append(left[i])
			i = i + 1
		while j < len(right) :
			r.append(right[j])
			j = j + 1
		return r


l = [8, 4, 3, 0, 1, 2, 13, 4, 5, 34,535, 433,6455,6135, 456, 35, 3456,345,3654, 63,536, 34,635]
print(merge(l))
