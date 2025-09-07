# Testando  validação dos dados processados

from src.Validação_modelo import ValidadorModelo

def test_validador_modelo():
    class MockModel:
        def fit(self, X, y):
            pass
        def score(self, X, y):
            return 0.85

    modelo = MockModel()
    validador = ValidadorModelo(modelo)
    
    X_train = [[1], [2], [3]]
    y_train = [0, 1, 0]
    X_test = [[4], [5]]
    y_test = [1, 0]
    
    modelo_treinado = validador.train_model(X_train, y_train)
    assert modelo_treinado is modelo
    
    acuracia = validador.evaluate_model(X_test, y_test)
    assert acuracia == 0.85
    
