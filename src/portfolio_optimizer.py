from pypfopt import EfficientFrontier


def optimize_max_sharpe(expected_returns, covariance_matrix):
    """
    Optimize portfolio for the maximum Sharpe Ratio.
    """

    ef = EfficientFrontier(
        expected_returns,
        covariance_matrix,
    )

    weights = ef.max_sharpe()

    cleaned_weights = ef.clean_weights()

    performance = ef.portfolio_performance(verbose=False)

    return ef, cleaned_weights, performance


def optimize_min_volatility(expected_returns, covariance_matrix):
    """
    Optimize portfolio for the minimum portfolio volatility.
    """

    ef = EfficientFrontier(
        expected_returns,
        covariance_matrix,
    )

    weights = ef.min_volatility()

    cleaned_weights = ef.clean_weights()

    performance = ef.portfolio_performance(verbose=False)

    return ef, cleaned_weights, performance