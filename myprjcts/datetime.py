import math
class datetime(object) :
	"""
	format is DD/MM/YYYY//HH/MM//AM/PM
	"""
	def __init__ (self, datetimestring) :
		self.d = datetimestring
	def get_date_time_string (self) :
		return self.d
	def set_date_time_string (self, new) :
		self.d = new
	def convert_int (self) :
		l = self.d.split("/")
	#	return l
		m = []
		a = l[-1]
		if a == "AM" :
			l[-1] = 1
		elif a == "PM" :
			l[-1] = 0
		else :
			return "time format is HH/MM AM/PM"
		for i in l :
			if i != '':
				m.append(int(i))
		return m
	def get_date(self) :
		if type(self.convert_int()[0]) == int :
			return self.convert_int()[0]
	def get_month(self) :
		if type(self.convert_int()[1]) == int :
			return self.convert_int()[1]
	def get_year(self) :
		if type(self.convert_int()[2]) == int :
			return self.convert_int()[2]
	def get_hour(self) :
		if type(self.convert_int()[3]) == int :
			return self.convert_int()[3]
	def get_minute(self) :
		if type(self.convert_int()[4]) == int :
			return self.convert_int()[4]
	def get_meridian(self) :
		if type(self.convert_int()[5]) == int :
			return self.convert_int()[5]

	def __sub__ (self, n) :
		"""
		output format = [YYYY, MM, DD, HH, MM]
		"""
		year = 365
		emonth = 30
		omonth = 31
		day = 24
		hr = 60
		y1 = self.get_year()
		y2 = n.get_year()
		m1 = self.get_month()
		m2 = n.get_month()
		d1 = self.get_date()
		d2 = n.get_date()
		h1 = self.get_hour()
		h2 = n.get_hour()
		m1 = self.get_minute()
		m2 = n.get_minute()
		ap1 = self.get_meridian()
		ap2 = n.get_meridian()
		l = [0, 0, 0, 0, 0]
		if abs(y1 - y2) > 0 :
			if m1 > m2 :
				l[2] = 0
			else :
				l[2] = 1
		


a = datetime("13/02/2004//06/32//AM")
b = datetime("13/02/2004//08/32//AM")
print(a - b)
