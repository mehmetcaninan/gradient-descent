#kütüphane
import numpy as  np

#veri seti
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

m = len(x)

#başlangıç değerleri
theta_0 = 0.0
theta_1 = 0.0
alpha = 0.01
num_iterations = 10

#hipotez modeli
def hipotez(theta_0, theta_1, x):
    return theta_0 + theta_1 * x

#gradient azalması
for i in range(num_iterations):
    h = hipotez(theta_0, theta_1, x)
    error = h - y
    gradient_theta_0 = (1/m) * np.sum(error)
    gradient_theta_1 = (1/m) * np.sum(error * x)

    theta_0 -= alpha * gradient_theta_0
    theta_1 -= alpha * gradient_theta_1

print(f"theta_0: {theta_0}, theta_1: {theta_1}, iterasyon: {num_iterations}")