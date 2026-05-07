import matplotlib.pyplot as plt

longitudes = [20, 30, 40, 50, 60, 70, 80, 90, 100]
tiempos = [0.92, 1.14, 1.29, 1.42, 1.53, 1.67, 1.78, 1.88, 1.99]
log_L = [2.9957, 3.4011, 3.6888, 3.9120, 4.0943, 4.2484, 4.3820, 4.4998, 4.6051]
log_T = [-0.0833, 0.1310, 0.2546, 0.3506, 0.4252, 0.5128, 0.5766, 0.6312, 0.6881]

A = -1.484
B = 0.470

plt.plot(longitudes, tiempos, 'bo')
plt.title("Grafica T vs L")
plt.xlabel("Longitud (cm)")
plt.ylabel("Tiempo (s)")
plt.grid()
plt.show()


plt.plot(log_L, log_T, 'ro')
x_linea = [min(log_L), max(log_L)]
y_linea = [A + B*x_linea[0], A + B*x_linea[1]]
plt.plot(x_linea, y_linea, 'b-')
plt.title("Grafica Ln T vs Ln L")
plt.xlabel("Ln L")
plt.ylabel("Ln T")
plt.grid()
plt.show()
