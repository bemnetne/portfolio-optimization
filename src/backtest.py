import pandas as pd


def simulate_portfolio(returns: pd.DataFrame, weights: dict):
    """
    Simulate a buy-and-hold portfolio.

    Parameters
    ----------
    returns : pd.DataFrame
        Daily asset returns during the backtest period.

    weights : dict
        Portfolio weights.

    Returns
    -------
    pd.Series
        Daily portfolio returns.
    """

    portfolio_returns = (
        returns * pd.Series(weights)
    ).sum(axis=1)

    return portfolio_returns


def cumulative_returns(portfolio_returns: pd.Series):
    """
    Compute cumulative portfolio returns.
    """

    return (1 + portfolio_returns).cumprod()