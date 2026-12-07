import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 100)

y1 = x ** 2
y2 = 2 * x + 1

plt.plot(x, y1, label="y=x²", color="red", marker="|")
plt.plot(x, y2, label="y=2x+1", color="cyan", marker="|")

plt.xlabel("x")
plt.ylabel("y")

plt.legend()
plt.grid(True)

plt.show()