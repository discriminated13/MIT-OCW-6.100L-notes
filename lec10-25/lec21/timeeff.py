import time
import math

def square(n) :
	"""
	n is a number
	return n^2
	"""
	s = 0
	for i in range(n) :
		s = s + n
	return s

def sq(n) :
	return n ** 2

def dsq(n) :
	d = {1 : 1, 2 : 4, 3 : 9, 5 : 25, 7 : 49, 11 : 121, 13 : 169, 17 : 289, 19 : 361}
	s = 0
	nu = 0
	bu = 0
	a = 0
	b = 0
	c = 0
	
	if n in d :
		return d[n]
	else :
		

def timeef(f, l) :
	for i in l :
		ts = time.time()
		f(i)
		te = time.time()
		dt = te - ts
		print(i, dt)


l = [1, 20, 300, 4000, 50000, 600000, 7000000, 80000000, 900000000]
#print(time(sq, l))
print(timeef(square, l))
#print(timeef(sq, l))
print(timeef(dsq, l))
