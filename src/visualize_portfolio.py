import matplotlib.pyplot as plt


FIGSIZE = (6, 5)


def plot_covariance_matrix(covariance_matrix):
    """
    Plot the covariance matrix as a heatmap.
    """

    fig, ax = plt.subplots(figsize=FIGSIZE)

    heatmap = ax.imshow(covariance_matrix, aspect="auto")

    ax.set_xticks(range(len(covariance_matrix.columns)))
    ax.set_xticklabels(covariance_matrix.columns)

    ax.set_yticks(range(len(covariance_matrix.index)))
    ax.set_yticklabels(covariance_matrix.index)

    plt.colorbar(heatmap)

    for i in range(len(covariance_matrix)):
        for j in range(len(covariance_matrix.columns)):
            ax.text(
                j,
                i,
                f"{covariance_matrix.iloc[i, j]:.3f}",
                ha="center",
                va="center",
                fontsize=9,
            )

    plt.title("Annualized Covariance Matrix")

    plt.tight_layout()

    plt.show()


def plot_efficient_frontier(
    results,
    sharpe_performance,
    min_vol_performance,
):
    plt.figure(figsize=(9,6))
    scatter = plt.scatter(
        results[:,1],
        results[:,0],
        c=results[:,2],
        cmap="viridis",
        s=8,
    )

    plt.colorbar(
        scatter,
        label="Sharpe Ratio",
    )

    # Maximum Sharpe Ratio Portfolio
    plt.scatter(
        sharpe_performance[1],
        sharpe_performance[0],
        marker="D",          # Diamond
        color="red",
        s=120,
        edgecolor="black",
        linewidth=1,
        label="Maximum Sharpe Ratio",
    )

    # Minimum Volatility Portfolio
    plt.scatter(
        min_vol_performance[1],
        min_vol_performance[0],
        marker="s",          # Square
        color="blue",
        s=120,
        edgecolor="black",
        linewidth=1,
        label="Minimum Volatility",
    )

    plt.xlabel("Portfolio Volatility")

    plt.ylabel("Expected Return")

    plt.title("Efficient Frontier")

    plt.legend()

    plt.grid(True)

    plt.show()

def plot_backtest(strategy, benchmark):
    """
    Compare cumulative returns of the optimized strategy and benchmark.
    """

    plt.figure(figsize=(13, 6))

    plt.plot(
        strategy,
        linewidth=2,
        label="Optimized Portfolio",
    )

    plt.plot(
        benchmark,
        linewidth=2,
        label="60/40 Benchmark",
    )

    plt.title("Backtesting: Optimized Portfolio vs Benchmark")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.show()