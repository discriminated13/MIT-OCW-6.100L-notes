def find_grades (grades, students) :
	"""
	grades is a dictionary key = name of stuents & value is their grades
	student is a list of student names
	return a list containing the grades for studs in the same order
	"""
	r = []

	for elem in students :
		r.append(grades[elem])

	return r


d = {"ana": "B", "matt" : "C", "john" : "B", "katy" : "D"}
s = ["matt", "katy"]

print(find_grades(d, s))
