class animal (object) :
	def __init__ (self, age) :
		self.a = age
		self.n = None
	def __str__ (self) :
		return "animal: " + str(self.n) + " :" + str(self.a)
	def get_age(self) :
		return self.a
	def get_name(self) :
		return self.n
	def set_age(self, o) :
		self.a = o.a
	def set_name(self, o = "") :
		self.n = o

class cat(animal) :
	def speak(self) :
		print("meow")
	def __str__ (self) :
		return "cat: " + str(self.n) + " :" + str(self.a)

class person(animal) :
	def __init__ (self, name, age) :
		animal.__init__(self, age)
		self.set_name(name)
		self.friends = []
	def __str__ (self) :
		return "person :" + str(self.n) + " :" + str(self.a)

def make_pets(d) :
	"""
	d is a dict mapping person : cat
	prints name of person and ":" name of cat
	"""
	for i in d :
		print("{",i.get_name(),":", d[i].get_name(),"}")

class student(person) :
	def __init__ (self, name, age, major = None) :
		person.__init__(self, name, age)
		self.major = major
	def change_major(self, o) :
		self.major = o.major
	def __str__ (self) :
		return "student: " + str(self.n) + " : " + str(self.a) + " |major: " + str(self.major)

class rabbit(animal) :
	tag = 1
	def __init__ (self, parent1 = None, parent2 = None) :
		Animal.__init__(self, age)
		self.p1 = parent1
		self.p2 = parent2
		self.rid = rabbit.tag
		rabbit.tag = rabbit.tag + 1

def tiy1(l1, l2) :
	"""
	l1 and l2 are lists of ints & strs of same len respectively
	creates a list of animals the same len of l1
	animal obj at index i has its attrs
	"""
	l3 = []
	for i in range(len(l2)) :
		a = animal(l1[i])
		a.set_name(l2[i])
		l3.append(a)

	return l3


l1 = [2, 5, 1]
l2 = ["bobfish", "crazyant", "parafox"]

animals = tiy1(l1, l2)
#print(animals)

#for i in animals :
#	print(i)


#c = cat(5)
#print(c)
#c.set_name("Bree")
#print(c)
#c.speak()

#p1 = person("jack", 12)
#p2 = person("jill", 20)

#print(p1, p2)


p1 = person("ana", 86)
p2 = person("james", 7)

c1 = cat(1)
c1.set_name("furball")

c2 = cat(2)
c2.set_name("fluffy")

d = {p1 : c1, p2 : c2}

make_pets(d)

s1 = student("debanjan", 22, "mathematics")
s2 = student("rai", 17)
print(s1, s2)
