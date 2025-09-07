# validação do modelo de Classificação

class ValidadorModelo:
    def __init__(self, modelo):
        self.modelo = modelo
    # Treina o modelo com os dados de treinamento e avalia com os dados de teste
    def train_model(self, X_train, y_train):
        self.modelo.fit(X_train, y_train)
        return self.modelo
    # Avalia o modelo e retorna a acurácia
    def evaluate_model(self, X_test, y_test):
        accuracy = self.modelo.score(X_test, y_test)
        return accuracy
        