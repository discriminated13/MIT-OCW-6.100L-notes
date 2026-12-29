class fraction(object) :
	def __init__(self, numerator, denominator) :
		self.n = numerator
		self.d = denominator
	def __str__ (self) :
		return "(" + str(self.n) + "/" + str(self.d) + ")"
	def __truediv__ (self, o) :

		def hcf(n, m) :
			"""
			n, m is an int
			returns the HCF of n, m
			"""
			l = []
			o = []
			i = 1
			while i <= max(n, m) :
				if n % i == 0 :
					l.append(i)

				if m % i == 0 :
					o.append(i)

				i = i + 1

			a = []
			for i in range(len(l)) :
				for j in range(len(o)) :
					if l[i] == o[j] :
						a.append(l[i])

			return max(a)

		top = self.n * o.d
		bottom = self.d * o.n

		b = hcf(top, bottom)
		if type(hcf(top, bottom)) == int :
			tn = top / b
			bn = bottom / b
		return fraction(tn, bn)


a = fraction(3, 4)
b = fraction(8, 6)
c = fraction(24, 36)
print(a / b)
print(c)
