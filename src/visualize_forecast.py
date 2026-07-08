import matplotlib.pyplot as plt


def plot_forecast(
    historical_data,
    forecast_df,
):
    plt.figure(figsize=(15,6))

    plt.plot(
        historical_data.index,
        historical_data["Adj Close"],
        label="Historical"
    )

    plt.plot(
        forecast_df["Date"],
        forecast_df["Forecast"],
        label="Forecast"
    )

    plt.title("Tesla Stock Price Forecast")

    plt.xlabel("Date")

    plt.ylabel("Adjusted Close")

    plt.legend()

    plt.grid(True)

    plt.show()

import matplotlib.pyplot as plt


def plot_forecasts(
    historical_data,
    lstm_forecast,
    arima_forecast,
):

    plt.figure(figsize=(16,7))

    # Historical
    plt.plot(
        historical_data["Date"],
        historical_data["Adj Close"],
        label="Historical Data",
        linewidth=1.5,
    )

    # LSTM
    plt.plot(
        lstm_forecast["Date"],
        lstm_forecast["Forecast"],
        color="red",
        linewidth=2,
        label="LSTM Forecast"
    )

    # ARIMA
    plt.plot(
        arima_forecast["Date"],
        arima_forecast["Forecast"],
        color="black",
        linestyle="--",
        linewidth=2,
        label="ARIMA Forecast"
    )
    # Confidence interval
    plt.fill_between(
        arima_forecast["Date"],
        arima_forecast["Lower CI"],
        arima_forecast["Upper CI"],
        alpha=0.15,
        color="orange",
        label="95% Confidence Interval",
    )

    plt.title("Tesla Future Stock Price Forecast")

    plt.xlabel("Date")
    plt.ylabel("Adjusted Close Price")

    plt.legend()

    plt.grid(True)

    plt.show()