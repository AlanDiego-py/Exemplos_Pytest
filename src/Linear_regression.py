# modelo de regressão linear simples
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler


def linear_regression_model(X, y):
    # Normalizar os dados
    scaler = MinMaxScaler()
    X_normalized = scaler.fit_transform(X)

    # Criar o modelo de regressão linear
    model = LinearRegression()
    model.fit(X_normalized, y)

    return model, scaler
