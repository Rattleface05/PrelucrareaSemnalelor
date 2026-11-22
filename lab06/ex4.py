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

