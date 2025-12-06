# import numpy as np
# import matplotlib.pyplot as plt

# # Create figure
# plt.figure(figsize=(12, 10))

# # --------------------------------------
# # 1. Circle
# # --------------------------------------
# angles = np.linspace(0, 2 * np.pi, 400)
# x_circle = np.cos(angles)
# y_circle = np.sin(angles)

# plt.subplot(2, 2, 1)
# plt.plot(x_circle, y_circle, color="blue", linewidth=3)
# plt.title("Circle", fontsize=14)
# plt.axis("equal")
# plt.grid(True)

# # --------------------------------------
# # 2. Sine Wave
# # --------------------------------------
# x = np.linspace(0, 10, 500)
# y = np.sin(x)

# plt.subplot(2, 2, 2)
# plt.plot(x, y, color="red", linewidth=3, linestyle="--")
# plt.title("Sine Wave", fontsize=14)
# plt.grid(True)

# # --------------------------------------
# # 3. Spiral
# # --------------------------------------
# t = np.linspace(0, 6 * np.pi, 500)
# r = t
# x_spiral = r * np.cos(t)
# y_spiral = r * np.sin(t)

# plt.subplot(2, 2, 3)
# plt.plot(x_spiral, y_spiral, color="green", linewidth=3)
# plt.title("Spiral", fontsize=14)
# plt.axis("equal")
# plt.grid(True)

# # --------------------------------------
# # 4. sin(h)/h
# # --------------------------------------
# h = np.linspace(-10, 10, 500)
# y_sinc = np.sinc(h / np.pi)

# plt.subplot(2, 2, 4)
# plt.plot(h, y_sinc, color="purple", linewidth=3, linestyle="-")
# plt.title("sin(h)/h", fontsize=14)
# plt.grid(True)

# # --------------------------------------
# # Improve layout
# # --------------------------------------
# plt.tight_layout()
# plt.show()
import numpy as np
import matplotlib.pyplot as plt

# ---- SECTION 1: Circle Plot ---- #

plt.figure(figsize=(6, 5))

angles = np.linspace(0, 2 * np.pi, 400)
x_circle = np.cos(angles)
y_circle = np.sin(angles)

plt.plot(x_circle, y_circle, color="blue", linewidth=3)
plt.title("Circle", fontsize=14)
plt.axis("equal")
plt.grid(True)

plt.show()
 


# ---- SECTION 2: Sine Wave ---- #

plt.figure(figsize=(6, 5))

x = np.linspace(0, 10, 500)
y = np.sin(x)

plt.plot(x, y, color="red", linewidth=3, linestyle="--")
plt.title("Sine Wave", fontsize=14)
plt.grid(True)

plt.show()


# ---- SECTION 3: Spiral ---- #

plt.figure(figsize=(6, 5))

t = np.linspace(0, 6 * np.pi, 500)
r = t
x_spiral = r * np.cos(t)
y_spiral = r * np.sin(t)

plt.plot(x_spiral, y_spiral, color="green", linewidth=3)
plt.title("Spiral", fontsize=14)
plt.axis("equal")
plt.grid(True)

plt.show()
import numpy as np
import matplotlib.pyplot as plt

# ---- SECTION 4: sin(h)/h ---- #

plt.figure(figsize=(6, 5))

h = np.linspace(-10, 10, 500)
y_sinc = np.sinc(h / np.pi)

plt.plot(h, y_sinc, color="purple", linewidth=3)
plt.title("sin(h)/h", fontsize=14)
plt.grid(True)

plt.show()
