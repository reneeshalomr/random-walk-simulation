import numpy as np
import matplotlib.pyplot as plt

def random_walk_1d(steps):
    position = 0
    walk = [position]

    for _ in range(steps):
        step = np.random.choice([-1, 1])
        position += step
        walk.append(position)

    return walk

def random_walk_2d(steps):
    x, y = 0, 0
    x_vals = [x]
    y_vals = [y]

    for _ in range(steps):
        dx, dy = np.random.choice([-1, 1]), np.random.choice([-1, 1])
        x += dx
        y += dy
        x_vals.append(x)
        y_vals.append(y)

    return x_vals, y_vals

def plot_1d_walk(walk):
    plt.figure()
    plt.plot(walk)
    plt.title("1D Random Walk")
    plt.xlabel("Steps")
    plt.ylabel("Position")
    plt.grid()
    plt.show()

def plot_2d_walk(x, y):
    plt.figure()
    plt.plot(x, y)
    plt.title("2D Random Walk")
    plt.xlabel("X Position")
    plt.ylabel("Y Position")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    steps = 1000

    # 1D Walk
    walk_1d = random_walk_1d(steps)
    plot_1d_walk(walk_1d)

    # 2D Walk
    x, y = random_walk_2d(steps)
    plot_2d_walk(x, y)