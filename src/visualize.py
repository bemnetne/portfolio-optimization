import matplotlib.pyplot as plt


FIGSIZE = (15, 6)


def plot_lstm_forecast(
    historical_data,
    forecast,
):
    """
    Plot historical prices and LSTM future forecast.
    """

    plt.figure(figsize=FIGSIZE)

    plt.plot(
        historical_data["Date"],
        historical_data["Adj Close"],
        label="Historical Data",
        linewidth=1.5,
    )

    plt.plot(
        forecast["Date"],
        forecast["Forecast"],
        color="red",
        linewidth=2,
        label="LSTM Forecast",
    )

    plt.axvline(
        forecast["Date"].iloc[0],
        color="gray",
        linestyle=":",
        linewidth=1.5,
        label="Forecast Start",
    )

    plt.title("Tesla Future Stock Price Forecast (LSTM)")
    plt.xlabel("Date")
    plt.ylabel("Adjusted Close Price")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.show()


def plot_arima_forecast(
    historical_data,
    forecast,
):
    """
    Plot historical prices and ARIMA forecast with confidence intervals.
    """

    plt.figure(figsize=FIGSIZE)

    plt.plot(
        historical_data["Date"],
        historical_data["Adj Close"],
        label="Historical Data",
        linewidth=1.5,
    )

    plt.plot(
        forecast["Date"],
        forecast["Forecast"],
        color="black",
        linestyle="--",
        linewidth=2,
        label="ARIMA Forecast",
    )

    plt.fill_between(
        forecast["Date"],
        forecast["Lower CI"],
        forecast["Upper CI"],
        color="orange",
        alpha=0.15,
        label="95% Confidence Interval",
    )

    plt.axvline(
        forecast["Date"].iloc[0],
        color="gray",
        linestyle=":",
        linewidth=1.5,
        label="Forecast Start",
    )

    plt.title("Tesla Future Stock Price Forecast (ARIMA)")
    plt.xlabel("Date")
    plt.ylabel("Adjusted Close Price")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.show()


def plot_combined_forecasts(
    historical_data,
    lstm_forecast,
    arima_forecast,
):
    """
    Compare LSTM and ARIMA future forecasts.
    """

    plt.figure(figsize=(16, 7))

    plt.plot(
        historical_data["Date"],
        historical_data["Adj Close"],
        label="Historical Data",
        linewidth=1.5,
    )

    plt.plot(
        lstm_forecast["Date"],
        lstm_forecast["Forecast"],
        color="red",
        linewidth=2,
        label="LSTM Forecast",
    )

    plt.plot(
        arima_forecast["Date"],
        arima_forecast["Forecast"],
        color="black",
        linestyle="--",
        linewidth=2,
        label="ARIMA Forecast",
    )

    plt.fill_between(
        arima_forecast["Date"],
        arima_forecast["Lower CI"],
        arima_forecast["Upper CI"],
        color="orange",
        alpha=0.15,
        label="ARIMA 95% Confidence Interval",
    )

    plt.axvline(
        lstm_forecast["Date"].iloc[0],
        color="gray",
        linestyle=":",
        linewidth=1.5,
        label="Forecast Start",
    )

    plt.title("Tesla Future Stock Price Forecast")
    plt.xlabel("Date")
    plt.ylabel("Adjusted Close Price")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.show()