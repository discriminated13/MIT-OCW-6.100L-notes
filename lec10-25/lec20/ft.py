class workout(object) :
	claories_per_hr = 200
	def __init__ (self, start, end, calories = None) :
		self.s = start
		self.e = end
		self.c = calories
		self.icon = "13"
		self.kind = "Workout"
	def get_start(self) :
		return self.s
	def get_end(self) :
		return self.e
	def get_calories(self) :
		return self.c
	def set_start(self, new) :
		self.s = new
	def set_end(self, new) :
		self.e = new
	def set_calories(self, new) :
		self.c = new


mw = workout("09/12/2026 1:32 PM", "09/12/2026 2:59PM", 200)
print(mw.__dict__.keys())
print(mw.__dict__.values())
print("------------------------------------")
print(workout.__dict__.keys())
print(workout.__dict__.values())
