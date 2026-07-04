import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    mean_absolute_percentage_error
)

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
def evaluate_lstm(
    model,
    X_test,
    y_test,
    scaler,
):
    """
    Evaluate an LSTM model.
    """

    predictions = model.predict(
        X_test,
        verbose=0,
    )

    predictions = scaler.inverse_transform(predictions)
    actual = scaler.inverse_transform(y_test)

    mae = mean_absolute_error(actual, predictions)

    rmse = np.sqrt(
        mean_squared_error(actual, predictions)
    )

    mape = mean_absolute_percentage_error(
        actual,
        predictions,
    )

    return {
        "predictions": predictions,
        "actual": actual,
        "MAE": mae,
        "RMSE": rmse,
        "MAPE": mape,
    }