import matplotlib.pyplot as plt 
import numpy as np

B = 1
t = np.linspace(-3,3,6000)
x = (np.sinc(B * t))**2

def x_caciula(t, ts, sample_points, samples):
    return sum((samples[n] * (np.sinc((t - sample_points[n]) / ts))) for n in range(len(samples)))


hz1 = np.linspace(-3,3,7)
ts1 = 6 / 7

hz1_5 = np.linspace(-3,3,11)
ts1_5 = 6 / 11

hz2 = np.linspace(-3,3,15)
ts2 = 6 / 15

hz4 = np.linspace(-3,3,29)
ts4 = 6 / 29



fig, (axs1, axs2) = plt.subplots(2,2)
fig.suptitle("sinc^2(Bt)")
plt.tight_layout()
fig.set_figwidth(10)
fig.set_figheight(8)

axs1[0].set_title("Fs = 1.00 Hz")
axs1[0].stem(hz1, (np.sinc(B * hz1))**2, linefmt='orange')
axs1[0].plot(t, (np.sinc(B * t))**2 )
axs1[0].plot(t,  x_caciula(t, ts1, hz1, (np.sinc(B * hz1))**2), c='green', linestyle='--')

axs1[1].set_title("Fs = 1.50 Hz")
axs1[1].stem(hz1_5, (np.sinc(B * hz1_5))**2, linefmt='orange' )
axs1[1].plot(t, x )
axs1[1].plot(t, x_caciula(t, ts1_5, hz1_5, (np.sinc(B * hz1_5))**2), c='green', linestyle='--')


axs2[0].set_title("Fs = 2.00 Hz")
axs2[0].stem(hz2, (np.sinc(B * hz2))**2, linefmt='orange' )
axs2[0].plot(t, x )
axs2[0].plot(t, x_caciula(t, ts2, hz2, (np.sinc(B * hz2))**2), c='green', linestyle='--')


axs2[1].set_title("Fs = 4.00 Hz")
axs2[1].stem(hz4, (np.sinc(B * hz4))**2, linefmt='orange' )
axs2[1].plot(t, x )
axs2[1].plot(t, x_caciula(t, ts4, hz4, (np.sinc(B * hz4))**2), c='green', linestyle='--')


plt.savefig("lab06/ex1.pdf")
plt.show()
