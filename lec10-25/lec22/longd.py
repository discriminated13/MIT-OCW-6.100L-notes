import math

def farthest(L) :
	"""
	L is a list of list of ints
	returns the farthest dist
	"""
	fd = 0
	d = 0
	l = []
	for i in range(len(L)) :
		for j in range(i + 1, len(L)) :
			p1 = L[i]
			p2 = L[j]
			d = math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)
			if d > fd :
				fd = d
				l.append((p1, p2))
	return (fd, l[-1])


l = [[2,2], [4,2], [4,6], [3,6], [2,8]]
print(farthest(l))
