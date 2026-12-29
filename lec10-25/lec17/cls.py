class coord (object) :
	def __init__ (self, xval, yval) :
		self.x = xval
		self.y = yval

	def dist (self, other) :
		x_dist = (self.x - other.x) ** 2
#		print(x_dist)
		y_dist = (self.y - other.y) ** 2
#		print(y_dist)
		return (x_dist + y_dist) ** 0.5


c = coord(3, 4)
o = coord(0, 0)
d = coord(1, 1)

l = [[c.x, o.x, d.x], [c.y, o.y, d.y]]
print(l, type(c))

print(c.dist(o))
