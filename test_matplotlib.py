import numpy as np
import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]

x = np.linspace(-100, 100, 5000)
y = x ** 2


plt.plot(x, y)

plt.title("y = x²")
plt.xlabel("x")
plt.ylabel("y")

plt.grid(True)

plt.show()