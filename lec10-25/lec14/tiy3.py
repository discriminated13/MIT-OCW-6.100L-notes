def count_matches (d) :
	"""
	d is a dict
	returns how many entries in d have the key eql to its val
	"""
#	n = 0
#	k = list(d.keys())
#	v = list(d.values())

#	for i in range(len(k)) :
#		for j in range(len(v)) :
#			if k[i] == v[j] :
#				n = n + 1
#
#	return n

	n = 0

	for i in d.keys() :
		if d[i] == i :
			n = n + 1

	return n

d = {1 : 2, 3 : 4, 5 : 6}
print(count_matches(d))

d1 = {1 : 2, "a" : "a", 5 : 5}
print(count_matches(d1))
