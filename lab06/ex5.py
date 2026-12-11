import numpy as np
import matplotlib.pyplot as plt


def signal(x):
    return np.sin(100 * x)

def dreptunghiulara(N):
    return [1] * N

def hanning(N):
    return [(1 - np.cos((2 * np. pi * n)/N)) for n in range(N)]

t = np.linspace(0,1,200)

fig, axs = plt.subplots(2)
fig.suptitle("Ex 5")
plt.tight_layout()


fig.set_figwidth(8)
fig.set_figheight(9)

axs[0].set_title("Fereastra Dreptunghiulara")
axs[0].plot(signal(t) * dreptunghiulara(len(t)))

axs[1].set_title("Fereastra Hanning")
axs[1].plot(signal(t) * hanning(len(t)))


plt.savefig("lab06/ex5.pdf")
plt.show()