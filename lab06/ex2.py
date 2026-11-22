import matplotlib.pyplot as plt 
import numpy as np

N = 100

x = np.random.random(N)

fig, (axs1, axs2) = plt.subplots(2,2)
fig.suptitle("Ex 2")
plt.tight_layout()


fig.set_figwidth(10)
fig.set_figheight(8)

axs1[0].set_title("x")
axs1[0].plot(range(len(x)), x)

x = np.convolve(x,x)
x = x / np.mean(x)
axs1[1].set_title("Prima convolutie")
axs1[1].plot(range(len(x)), x)

x = np.convolve(x,x)
x = x / np.mean(x)
axs2[0].set_title("A doua convolutie")
axs2[0].plot(range(len(x)), x)

x = np.convolve(x,x)
x = x / np.mean(x)
axs2[1].set_title("A treia convolutie")
axs2[1].plot(range(len(x)), x)


plt.savefig("lab06/ex2.pdf")
plt.show()
