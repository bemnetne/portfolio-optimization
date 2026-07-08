import numpy as np


def simulate_efficient_frontier(
    expected_returns,
    covariance_matrix,
    n_portfolios=10000,
):
    """
    Generate random portfolios for the Efficient Frontier.
    """

    num_assets = len(expected_returns)

    results = []

    weights_list = []

    for _ in range(n_portfolios):

        weights = np.random.random(num_assets)

        weights /= np.sum(weights)

        portfolio_return = np.dot(
            weights,
            expected_returns,
        )

        portfolio_volatility = np.sqrt(
            np.dot(
                weights.T,
                np.dot(
                    covariance_matrix,
                    weights,
                ),
            )
        )

        sharpe_ratio = portfolio_return / portfolio_volatility

        results.append(
            [
                portfolio_return,
                portfolio_volatility,
                sharpe_ratio,
            ]
        )

        weights_list.append(weights)

    return (
        np.array(results),
        weights_list,
    )