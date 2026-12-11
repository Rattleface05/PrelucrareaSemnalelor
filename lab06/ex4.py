import matplotlib.pyplot as plt 
import numpy as np

n = 20
d = 6

def signal(x):
    return np.sin(2 * x + np.pi/4) + np.cos(3 * x + np.pi/3)

x = np.linspace(0,1,20)
y = np.concat((x[d:], x[:d]))

# print(x)
# print(y)

print(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))
print(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x))))

fig, axs = plt.subplots(2)
fig.suptitle("Ex 4")
plt.tight_layout()


fig.set_figwidth(8)
fig.set_figheight(9)

axs[0].set_title(f"Prin inmultire, iese deplasare {np.argmax(np.abs(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))) / 2 - 1}")
axs[0].plot(range(len(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))), np.abs(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y))))
axs[0].stem(np.argmax(np.abs(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))), max(np.abs(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))), linefmt='orange')

axs[1].set_title(f"Prin impartire, iese deplasare {np.argmax(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x)))) / 2 - 1}")
axs[1].plot(range(len(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x))))), np.abs(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x)))))
axs[1].stem(np.argmax(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x)))), max(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x)))),  linefmt='orange')

print(f"Prin inmultire, iese deplasare {np.argmax(np.abs(np.fft.ifft(np.conjugate(np.fft.fft(x)) * np.fft.fft(y)))) / 2 - 1}")
print(f"Prin impartire, iese deplasare {np.argmax(np.fft.ifft(np.divide(np.fft.fft(y), np.fft.fft(x)))) / 2 - 1}")

plt.savefig("lab06/ex4.pdf")
plt.show()