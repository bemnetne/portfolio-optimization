from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.optimizers import Adam


def build_lstm_model(
    window_size,
    units=64,
    layers=1,
    dropout_rate=0.2,
    learning_rate=0.001,
):
    model = Sequential()

    if layers == 1:

        model.add(
            LSTM(
                units,
                input_shape=(window_size, 1)
            )
        )

        model.add(Dropout(dropout_rate))

    else:

        model.add(
            LSTM(
                units,
                return_sequences=True,
                input_shape=(window_size, 1)
            )
        )

        model.add(Dropout(dropout_rate))

        model.add(
            LSTM(units // 2)
        )

        model.add(Dropout(dropout_rate))

    model.add(Dense(1))

    model.compile(
        optimizer=Adam(learning_rate=learning_rate),
        loss="mse"
    )

    return model