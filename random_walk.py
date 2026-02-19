import random
import matplotlib.pyplot as plt


def random_walk_1d(n: int) -> list[int]:
    position = 0
    positions = [position]
    for _ in range(n):
        step = random.choice([-1, 1])
        position += step
        positions.append(position)
    return positions


def plot_random_walk(positions: list[int], filename: str = "random_walk.png") -> None:
    steps = list(range(len(positions)))

    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(steps, positions, linewidth=0.8, color="blue", alpha=0.85)
    ax.axhline(y=0, color="black", linewidth=0.8, linestyle="--", alpha=0.4)
    ax.fill_between(steps, positions, alpha=0.15, color="blue")

    ax.set_title(f"1D Random Walk ({len(positions) - 1} steps)", fontsize=16, fontweight="bold")
    ax.set_xlabel("Step", fontsize=12)
    ax.set_ylabel("Position", fontsize=12)
    ax.grid(True, linestyle="--", alpha=0.3)

    final_pos = positions[-1]
    ax.annotate(
        f"Final: {final_pos}",
        xy=(steps[-1], final_pos),
        xytext=(-60, 15),
        textcoords="offset points",
        arrowprops=dict(arrowstyle="->", color="gray"),
        fontsize=10,
        color="darkred",
    )

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    print(f"Graph saved to '{filename}'")
    plt.show()


if __name__ == "__main__":
    N = 1000
    positions = random_walk_1d(N)

    print(f"Steps       : {N}")
    print(f"Start       : {positions[0]}")
    print(f"End         : {positions[-1]}")
    print(f"Max position: {max(positions)}")
    print(f"Min position: {min(positions)}")

    plot_random_walk(positions)
