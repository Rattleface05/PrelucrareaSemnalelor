import numpy as np
import matplotlib.pyplot as plt
import scipy

x = np.genfromtxt("lab05/Train.csv", delimiter=',')[1:]
x = [list[2] for list in x]

# a)
x = x[0:72]
Fs = 1/3600 # Fs = 1/3600 Hz in Train.csv, odata la ora


# b)
b_convoultions = [np.convolve(x, np.ones(w), 'valid') for w in [5, 9, 13, 17]]

fig, axs = plt.subplots(4)
fig.suptitle("Ex 6 a)")
plt.tight_layout()


fig.set_figwidth(8)
fig.set_figheight(9)


for (i, w) in zip([0,1,2,3],[5, 9, 13, 17]):
    axs[i].set_title(f"w = {w}")
    axs[i].plot(np.convolve(x, np.ones(w), 'valid'))


plt.savefig("lab06/ex6a.pdf")
plt.show()

# c)

Fn = Fs / 2 # Frecventa Nyquist

F_cutoff = 1 / (3600 * 24) # 24 de ore

print(f"Frecventa normalizata este de {F_cutoff/Fn}")

# d)
#Transformarile din lab05
# X = np.fft.fft(x)
# X = np.abs(X/72)
# X = X[:72//2]
# f = Fs*np.linspace(0,72//2,72//2)/72


filtru_butter = scipy.signal.butter(5, F_cutoff/Fn, btype='lowpass')
filtru_cheby = scipy.signal.cheby1(5, 5, F_cutoff/Fn, btype='lowpass')
# print(filtru_butter)


# e)
fig, ax = plt.subplots()
fig.suptitle("Ex 6 e)")
plt.tight_layout()


fig.set_figwidth(8)
fig.set_figheight(9)


ax.set_title("Semnalul brut si prelucrat")
l1, = ax.plot(x)

l2, = ax.plot(scipy.signal.filtfilt(filtru_butter[0], filtru_butter[1], x),)

l3, = ax.plot(scipy.signal.filtfilt(filtru_cheby[0], filtru_cheby[1], x))

ax.legend((l1, l2, l3), ('Brut', 'Butter', 'Chebyshev'), loc='upper right', shadow=True)
ax.set_xlabel("Timp")
ax.set_ylabel("Amplitudine")

# Alegem filtrul Chebyshev deoarece este mai consistent

plt.savefig("lab06/ex6e.pdf")
plt.show()

#f)
fig, (axs1,axs2) = plt.subplots(2,4)
fig.suptitle("Ex 6 f)")
plt.tight_layout()


fig.set_figwidth(16)
fig.set_figheight(17)

ordins = [3,5,7,9]

for (ax,ordin) in zip(axs1,ordins):
    ax.set_title(f"Ordin {ordin} si rp = 5dB")
    l1, = ax.plot(x)


    filtru_butter = scipy.signal.butter(ordin, F_cutoff/Fn, btype='lowpass')
    filtru_cheby = scipy.signal.cheby1(ordin, 5, F_cutoff/Fn, btype='lowpass')

    l2, = ax.plot(scipy.signal.filtfilt(filtru_butter[0], filtru_butter[1], x),)

    l3, = ax.plot(scipy.signal.filtfilt(filtru_cheby[0], filtru_cheby[1], x))

    ax.legend((l1, l2, l3), ('Brut', 'Butter', 'Chebyshev'), loc='upper right', shadow=True)
    ax.set_xlabel("Timp")
    ax.set_ylabel("Amplitudine")

for (ax,ordin) in zip(axs2,ordins):
    ax.set_title(f"Ordin {ordin} si rp = 10dB")
    l1, = ax.plot(x)


    filtru_butter = scipy.signal.butter(ordin, F_cutoff/Fn, btype='lowpass')
    filtru_cheby = scipy.signal.cheby1(ordin, 10, F_cutoff/Fn, btype='lowpass')

    l2, = ax.plot(scipy.signal.filtfilt(filtru_butter[0], filtru_butter[1], x),)

    l3, = ax.plot(scipy.signal.filtfilt(filtru_cheby[0], filtru_cheby[1], x))

    ax.legend((l1, l2, l3), ('Brut', 'Butter', 'Chebyshev'), loc='upper right', shadow=True)
    ax.set_xlabel("Timp")
    ax.set_ylabel("Amplitudine")


# Alegem filtrul Chebyshev cu ordin = 7 si rp = 5dB ca cel mai bun filtru
plt.savefig("lab06/ex6f.pdf")
plt.show()


