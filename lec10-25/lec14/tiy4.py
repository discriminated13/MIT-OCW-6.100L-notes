my_d = {"ana" : {"mq" : [10], "ps" : [10, 10]},
	"bob" : {"ps" : [7, 8], "mq" : [8]},
	"eric" : {"mq" : [3], "ps" : [0]}}

def get_average(data, what) :
	alldata = []

	for s in data :
		alldata.append(data[s][what])

	return alldata

print(get_average(my_d, "mq"))
