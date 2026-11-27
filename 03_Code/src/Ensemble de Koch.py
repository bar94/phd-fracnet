import numpy as np
import matplotlib.pyplot as plt

D = 1.7

r = np.logspace(-2, 0, 100)
N = r**(-D)

plt.figure(figsize=(6,4))
plt.loglog(r, N)
plt.xlabel("r")
plt.ylabel("N(r)")
plt.title("Loi de puissance")   