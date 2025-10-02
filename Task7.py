import numpy as np
import matplotlib.pyplot as plt

def simulate_two_dice(N:int= 100_000, seed:int=42) -> tuple[np.ndarray, int]:
    '''
    Simulate N rolls of two fair dice and return empirical counts for sums 2..12.
        Args:
            N: Number of rolls to simulate
            seed: Random seed for reproducibility
        Returns:
            counts: Array of counts for sums 2..12
            N: Total number of rolls
    '''
    rng = np.random.default_rng(seed)
    die1 = rng.integers(1, 7, size=N)
    die2 = rng.integers(1, 7, size=N)
    sums = die1 + die2
    counts = np.bincount(sums, minlength=13)[2:13]  # counts for sums 2..12
    return counts, N

def print_table(counts: np.ndarray, N: int) -> None:
    '''
    Print a formatted table comparing Monte Carlo vs analytical probabilities.
        Args:
            counts: Array of counts for sums 2..12
            N: Total number of rolls   
    '''
    emp_prob = counts / N
    sums = np.arange(2, 13)  # 2..12
    theo_counts = np.array([min(s-1, 13-s) for s in sums])
    theo_prob = theo_counts / 36.0

    print(f"\nTwo-dice sum probabilities (N = {N:,})")
    print("-" * 96)
    print(f"{'Sum':>3} | {'Monte Carlo p':>12} | {'Analytical p':>12} | {'Abs diff (Analytical - Monte Carlo)':>35} | {'Rel diff %':>10} | {'Count':>8}")
    print("-" * 96)
    for s, ep, tp, c in zip(range(2, 13), emp_prob, theo_prob, counts):
        abs_diff = abs(ep - tp)
        rel_diff = (abs_diff / tp * 100.0) if tp > 0 else float('nan')
        print(f"{s:>3} | {ep:12.6f} | {tp:12.6f} | {abs_diff:36.6f} | {rel_diff:10.3f} | {c:8d}")
    print("-" * 96)

def plot_probs(counts: np.ndarray, N: int) -> None:
    '''
    Plot empirical vs analytical probabilities.
        Args:
            counts: Array of counts for sums 2..12
            N: Total number of rolls   
    '''
    emp_prob = counts / N
    x = np.arange(2, 13)
    theo_prob = np.array([1,2,3,4,5,6,5,4,3,2,1]) / 36.0

    plt.figure(figsize=(8, 4.5))
    plt.bar(x - 0.15, emp_prob, width=0.3, label="Monte Carlo")
    plt.bar(x + 0.15, theo_prob, width=0.3, label="Analytical")
    plt.xticks(x)
    plt.xlabel("Sum of two dice")
    plt.ylabel("Probability")
    plt.title(f"Two-dice sum probabilities (N = {N:,})")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # number of simulated rolls (increase for smoother match to theory)
    N = 100_000

    counts, N = simulate_two_dice(N=N, seed=42)
    print_table(counts, N)
    plot_probs(counts, N)