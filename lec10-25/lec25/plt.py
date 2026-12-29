import matplotlib.pyplot as plt

x = list(range(100))
y = []
for i in x :
	y.append(i ** 2)

plt.plot(x, y)
plt.show()
