import pandas as pd


TRADING_DAYS = 252


def calculate_covariance_matrix(returns: pd.DataFrame):
    """
    Calculate the annualized covariance matrix.

    Parameters
    ----------
    returns : pd.DataFrame
        Historical daily returns for all assets.

    Returns
    -------
    pd.DataFrame
        Annualized covariance matrix.
    """

    covariance_matrix = returns.cov() * TRADING_DAYS

    return covariance_matrix