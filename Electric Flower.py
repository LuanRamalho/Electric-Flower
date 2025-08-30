import matplotlib.pyplot as plt
import numpy as np

plt.style.use("dark_background")

# Cria 1500 valores igualmente espaçados entre 0 e 2π
theta = np.linspace(0, 2 * np.pi, 1500)

# Calcula o raio para cada ângulo
r = 1 + 0.3 * np.cos(12 * theta)

# Converte coordenadas polares para cartesianas
x = r * np.cos(theta)
y = r * np.sin(theta)

# Cria o gráfico de dispersão
plt.scatter(x, y, c=theta, cmap="rainbow", s=4)
plt.axis("equal")
plt.show()
