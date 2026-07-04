def train_lstm(
    model,
    X_train,
    y_train,
    early_stop,
    epochs=50,
    batch_size=32,
):
    """
    Train an LSTM model.
    """

    history = model.fit(
        X_train,
        y_train,
        validation_split=0.1,
        epochs=epochs,
        batch_size=batch_size,
        callbacks=[early_stop],
        verbose=0,
    )

    return history