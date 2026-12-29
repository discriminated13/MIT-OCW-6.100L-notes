class circle(object) :
	def __init__ (self, radius) :
		self.r = radius
	def get_radius (self) :
		return self.r
	def set_radius(self, radi) :
		self.r = radi
	def get_area (self) :
		return (3.1415926535 * (self.r) **2)
	def equal (self, c) :
		if type(c) == circle :
			if self.get_radius() == c.get_radius() :
				return True
			else :
				return False
		else :
			raise TypeError("Sorry but you have to choose a type of circle")
	def bigger(self, c) :
		if type(c) == circle :
			if self.get_radius() > c.get_radius() :
				return self.r
			else :
				return c.get_radius()
		else :
			raise TypeError("Sorry but you have to choose a type of circle")


a = circle(4)
b = circle(5)
c = 5

print(a.get_radius(), b.get_radius())

a.set_radius(13)
print(a.get_radius(), b.get_radius())

print(a.get_area())
print(a.equal(b))
print("----------------")
print(a.equal(b))
print("----------------")

print(a.bigger(b))

print(a.r)
print(b.r)
