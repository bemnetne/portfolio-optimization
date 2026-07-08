import numpy as np


def generate_forecast(
    model,
    last_window,
    scaler,
    forecast_days,
):
    """
    Generate multi-step LSTM forecasts.
    """

    window = last_window.copy()

    forecasts = []

    for _ in range(forecast_days):

        prediction = model.predict(
            window.reshape(1, window.shape[0], 1),
            verbose=0,
        )

        forecasts.append(
            prediction[0,0]
        )

        window = np.vstack(
            (
                window[1:],
                prediction
            )
        )

    forecasts = np.array(
        forecasts
    ).reshape(-1,1)

    forecasts = scaler.inverse_transform(
        forecasts
    )

    return forecasts.flatten()