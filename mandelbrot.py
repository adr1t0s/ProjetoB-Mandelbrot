import numpy as np
import matplotlib.pyplot as plt

def mandelbrot_iterations(c, max_iter=100, R=2.0):
    z = 0 + 0j
    for n in range(max_iter):
        z = z*z + c
        if abs(z) > R:
            return n
    return max_iter

def compute_mandelbrot(width=800, height=600,
                       x_min=-2.5, x_max=1.0,
                       y_min=-1.5, y_max=1.5,
                       max_iter=100, R=2.0):

    image = np.zeros((height, width))

    for py in range(height):
        y = y_min + (py / (height - 1)) * (y_max - y_min)
        for px in range(width):
            x = x_min + (px / (width - 1)) * (x_max - x_min)
            c = complex(x, y)
            it = mandelbrot_iterations(c, max_iter=max_iter, R=R)
            image[py, px] = it

    return image

def main():
    iter_values = [50, 100, 300, 800]

    for max_iter in iter_values:
        print(f"Generando imagen con max_iter = {max_iter} ...")
        image = compute_mandelbrot(max_iter=max_iter)

        plt.figure(figsize=(8, 6))
        plt.imshow(image, extent=[-2.5, 1.0, -1.5, 1.5], cmap='hot')
        plt.xlabel("Re(c)")
        plt.ylabel("Im(c)")
        plt.title(f"Conjunto de Mandelbrot (max_iter = {max_iter})")
        plt.colorbar(label="Iterações até escapar")

        filename = f"mandelbrot_{max_iter}.png"
        plt.savefig(filename, dpi=300)
        plt.close()
        print(f"Imagen guardada: {filename}")

    print("Todas las imágenes fueron generadas.")

if __name__ == "__main__":
    main()
