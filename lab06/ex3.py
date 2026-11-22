import matplotlib.pyplot as plt 
import numpy as np

N = 4

np.random.seed(58008)
coef_p = np.floor(np.random.random(N) * 100 - 50)
np.random.seed(42067)
coef_q = np.floor(np.random.random(N) * 100 - 50)

def p(x):
    return [(coef_p[n] * x ** n) for n in range(N)]

def q(x):
    return [(coef_q[n] * x ** n) for n in range(N)]

def r_conv(x):
    return np.real(np.convolve(p(x), q(x)))

def r_fft(x):
    return np.real(np.fft.ifft(np.fft.fft(p(x), 2 * N -1) * np.fft.fft(q(x), 2 * N -1)))

    

fig, axs = plt.subplots(2)
fig.suptitle("Ex 3")
plt.tight_layout()


x = 5

fig.set_figwidth(8)
fig.set_figheight(9)

axs[0].set_title(f"Convolutie standard pentru x = {x}")
axs[0].plot(range(N * 2 - 1), r_conv(x))
axs[0].set_xlabel(f"Suma pentru convolutie = {np.sum(r_conv(x))}")

axs[1].set_title(f"Inmultire cu FFT pentru x = {x}")
axs[1].plot(range(N * 2 - 1), r_fft(x))
axs[1].set_xlabel(f"Suma pentru FFT = {np.sum(r_fft(x))}")


plt.savefig("lab06/ex3.pdf")
plt.show()
