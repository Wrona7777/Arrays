import matplotlib.pyplot as plt
import math

x = []
y = []

for kat in range(0, 361):
    x.append(kat)
    
    radiany = math.radians(kat)
    y.append(math.sin(radiany))

plt.plot(x, y)
plt.show()