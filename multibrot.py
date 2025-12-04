import numpy as np
import matplotlib.pyplot as plt

def multibrot_iterations(c, d=3, max_iter=250, R=2.0):
    z = 0 + 0j
    for n in range(max_iter):
        z = z**d + c
        if abs(z) > R:
            return n
    return max_iter

def compute_multibrot(d=3, width=800, height=600,
                       x_min=-2.0, x_max=2.0,
                       y_min=-2.0, y_max=2.0,
                       max_iter=250, R=2.0):

    image = np.zeros((height, width))

    for py in range(height):
        y = y_min + (py / (height - 1)) * (y_max - y_min)
        for px in range(width):
            x = x_min + (px / (width - 1)) * (x_max - x_min)
            c = complex(x, y)
            it = multibrot_iterations(c, d=d, max_iter=max_iter, R=R)
            image[py, px] = it

    return image

def main():
    d = 3
    image = compute_multibrot(d=d, max_iter=300)

    plt.figure(figsize=(8, 6))
    plt.imshow(image, extent=[-2, 2, -2, 2], cmap='hot')
    plt.title(f"Conjunto Multibrot para d = {d}")
    plt.colorbar()
    plt.savefig("multibrot.png", dpi=300)
    plt.close()

    print("Imagem Multibrot gerada: multibrot.png")

if __name__ == "__main__":
    main()
