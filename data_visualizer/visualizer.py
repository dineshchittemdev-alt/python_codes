import matplotlib.pyplot as plt

def main():
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 1, 8, 5]
    plt.plot(x, y, marker="o")
    plt.title("Sample Data Visualization")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
