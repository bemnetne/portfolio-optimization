import numpy as np
import pandas as pd


TRADING_DAYS = 252


def evaluate_portfolio(portfolio_returns: pd.Series):
    """
    Evaluate portfolio performance.
    """

    cumulative_returns = (1 + portfolio_returns).cumprod()

    total_return = cumulative_returns.iloc[-1] - 1

    annualized_return = (
        (1 + total_return) ** (TRADING_DAYS / len(portfolio_returns))
    ) - 1

    annualized_volatility = (
        portfolio_returns.std() * np.sqrt(TRADING_DAYS)
    )

    sharpe_ratio = (
        annualized_return / annualized_volatility
    )

    running_max = cumulative_returns.cummax()

    drawdown = (
        cumulative_returns - running_max
    ) / running_max

    max_drawdown = drawdown.min()

    return {
        "Total Return": total_return,
        "Annualized Return": annualized_return,
        "Sharpe Ratio": sharpe_ratio,
        "Maximum Drawdown": max_drawdown,
    }