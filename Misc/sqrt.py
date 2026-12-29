x = int(input("SQ rt no.?: "))
g = 0
what = False
isNegative = False

while g**2 <= abs(x) :
	if g**2 == x and x >= 0 :
		what =True
		break
	elif x < 0 :
		isNegative = True
	else :
		what = False
	g = g + 1

if (what) :
	print("sq of", x, "is", g)
elif (not what and not isNegative) :
	print("No sqrt")
else :
	print("Sorry no sq for neg nums")

