def sum(n) :
	count = 2
	total = 0
	for i in range(1, n + 1) :
		total = total + i
		count = count + 3
	print("time unit:",count)
	return total

def sq(n) :
	c  = 1
	sq = 0
	for i in range(1, n + 1) :
		c = c + 1
		for j in range(1, n + 1) :
			sq = sq + 1
			c = c + 3
	print("time unit:", c)
	return sq
print(sum(10000))
print(sq(1))
