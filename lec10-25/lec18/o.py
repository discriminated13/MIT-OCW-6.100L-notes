class coordinate(object) :
	def __init__ (self, x, y) :
		self.x = x
		self.y = y

	def dist (self, o) :
		x_dist = (self.x - o.x) ** 2
		y_dist = (self.y - o.y) ** 2
		return (x_dist + y_dist) ** 0.5

	def to_origin (self) :
		self.x = 0
		self.y = 0

	def __str__ (self) :
		return "<(" + str(self.x) + ", " + str(self.y) + ")>"


class circle(object) :
	def __init__ (self, center_coordinate, radius) :
		if type(center_coordinate) == coordinate and (type(radius) == float or type(radius) == int):
			self.c = center_coordinate
			self.r = radius
		else :
			raise ValueError("the center of the circle have to be a coordinate object and radius be float")

	def is_inside(self, p) :
		return self.c.dist(p) <= self.r

class fraction(object) :
	def __init__ (self, numerator, denominator) :
		self.x = numerator
		self. y = denominator

	def __mul__(self, o) :
		top = self.x * o.x
		bottom = self.y * o.y
		return fraction(top, bottom)

	def __add__(self, o) :
		top = self.x * o.y + o.x * self.y
		bottom = self.y * o.y
		return fraction(top, bottom)

	def __truediv__(self, o) :
		top = self.x * o.y
		bottom = self.y * o.x
		return fraction(top, bottom)

	def invert(self) :
		(self.x, self.y) = (self.y, self.x)

	def get_inverse(self) :
		return fraction(self.y, self.x)

	def __str__ (self) :
		if self.y != 1 :
			return "(" + str(self.x) + "/" + str(self.y) + ")"
		else :
			return str(self.x)

	def __float__ (self) :
		return self.x / self.y


f1 = fraction(3, 4)
f2 = fraction(5, 1)
print(f1)
print(f2)
c = f1 + f2
print(type(c))
print(c)
print(f1/f2)
print(f2.get_inverse())
