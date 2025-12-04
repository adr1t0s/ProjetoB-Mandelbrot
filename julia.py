import numpy as np
import matplotlib.pyplot as plt

def julia_iterations(z0, c, max_iter=200, R=2.0):
    z = z0
    for n in range(max_iter):
        z = z*z + c
        if abs(z) > R:
            return n
    return max_iter

def compute_julia(c, width=800, height=600,
                  x_min=-2.0, x_max=2.0,
                  y_min=-2.0, y_max=2.0,
                  max_iter=200, R=2.0):

    image = np.zeros((height, width))

    for py in range(height):
        y = y_min + (py / (height - 1)) * (y_max - y_min)
        for px in range(width):
            x = x_min + (px / (width - 1)) * (x_max - x_min)
            z0 = complex(x, y)
            it = julia_iterations(z0, c, max_iter=max_iter, R=R)
            image[py, px] = it

    return image

def main():
    cs = [complex(-0.8, 0.156), complex(0.285, 0.01)]
    names = ["julia_1.png", "julia_2.png"]

    for c, name in zip(cs, names):
        image = compute_julia(c, max_iter=300)
        plt.figure(figsize=(8, 6))
        plt.imshow(image, extent=[-2, 2, -2, 2], cmap='hot')
        plt.title(f"Conjunto de Julia para c = {c}")
        plt.colorbar()
        plt.savefig(name, dpi=300)
        plt.close()

    print("Imagens de Julia geradas: julia_1.png e julia_2.png")

if __name__ == "__main__":
    main()
