import matplotlib.pyplot as plt

x = []
y = []

for n in range(-100, 101):
    x.append(n)

for n in x:
    val = n**2 - 3
    y.append(val)

plt.plot(x,y)
plt.show()