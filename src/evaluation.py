from sklearn.metrics import mean_squared_error, mean_absolute_error
import math


def evaluate_model(model, X_test, y_test):
    preds = model.predict(X_test)
    mse = mean_squared_error(y_test, preds)
    mae = mean_absolute_error(y_test, preds)
    rmse = math.sqrt(mse)
    return {"rmse": rmse, "mae": mae}
