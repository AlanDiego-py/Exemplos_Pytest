from src.Linear_regression import linear_regression_model


def test_linear_regression_model():
    # Dados de exemplo
    X = [[1], [2], [3], [4], [5]]
    y = [2, 3, 5, 7, 11]

    model, scaler = linear_regression_model(X, y)

    # Verificar se o modelo foi treinado corretamente
    assert model is not None
    assert scaler is not None

    # Fazer uma previsão e verificar se o resultado é razoável
    X_test = [[6]]
    X_test_normalized = scaler.transform(X_test)
    prediction = model.predict(X_test_normalized)

    assert len(prediction) == 1
    assert prediction[0] > 0  # A previsão deve ser um número positivo