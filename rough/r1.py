def gf(i):
	"""
	i is a list of strings
	returns a dict of words and times of occurence
	"""
	d = {}
	num = 1

	for w in i :
		if w not in d :
			d[w] = num
		else :
			d[w] = d[w] + 1
			print(d[w])

	return d

l = ["hello", "world", "word", "debanjan", "biswas", "hello", "debanjan", "hello", "hello", "i", "hello"]

print(gf(l))
