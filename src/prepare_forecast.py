from sklearn.preprocessing import MinMaxScaler


def prepare_forecast_data(
    data,
    target_column,
    window_size,
):
    """
    Prepare the last sequence required for forecasting.

    Returns
    -------
    scaler
        Fitted MinMaxScaler

    last_window
        Last scaled sequence

    historical_prices
        Original adjusted close prices
    """
    prices = data[[target_column]]

    scaler = MinMaxScaler()

    scaled_prices = scaler.fit_transform(prices)

    last_window = scaled_prices[-window_size:]

    return scaler, last_window, prices