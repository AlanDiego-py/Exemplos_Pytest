
class ProcessadorDados:
    def __init__(self, dados):
        self.dados = dados

    def limpar_dados(self):
        # Implementar lógica de limpeza de dados
        self.dados = [dado.strip() for dado in self.dados if isinstance(dado, str)]
        return self.dados

    def transformar_dados(self):
        # Implementar lógica de transformação de dados
        self.dados = [dado.upper() for dado in self.dados]
        return self.dados

    def salvar_dados(self, caminho_arquivo):
        # Implementar lógica para salvar dados em um arquivo
        with open(caminho_arquivo, 'w') as arquivo:
            for dado in self.dados:
                arquivo.write(f"{dado}\n")
        print(f"Dados salvos em {caminho_arquivo}")