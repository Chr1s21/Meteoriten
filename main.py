import numpy as np
import csv

N = 10000
r = np.random.uniform(2, 10, N)
a = np.random.uniform(0, 2*np.pi, N)
z = np.sin(a*2) * 0.2

with open("meteorites.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["x", "y", "z"])
    for i in range(N):
        writer.writerow([r[i]*np.cos(a[i]), r[i]*np.sin(a[i]), z[i]])
