totalTickets = int(input("How many tickets?"))

for alyssaT in range(20, totalTickets) :
	benT = alyssaT - 20
	cindyT = 2 * alyssaT
	totalTs = totalTickets
	totalSold = (alyssaT + benT + cindyT)
	if (totalSold == totalTs) :
		print("Alyssa sold:", alyssaT)
		print("Ben sold:", benT)
		print("Cindy sold:", cindyT)
