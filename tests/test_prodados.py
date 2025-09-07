from src.Pipeline_dados import ProcessadorDados

def test_limpar_dados():
    dados = ["  dado1  ", "dado2", None, "  dado3"]
    processador = ProcessadorDados(dados)
    dados_limpos = processador.limpar_dados()
    assert dados_limpos == ["dado1", "dado2", "dado3"]

def test_transformar_dados():
    dados = ["dado1", "dado2", "dado3"]
    processador = ProcessadorDados(dados)
    dados_transformados = processador.transformar_dados()
    assert dados_transformados == ["DADO1", "DADO2", "DADO3"]

def test_salvar_dados(tmp_path):
    dados = ["DADO1", "DADO2", "DADO3"]
    processador = ProcessadorDados(dados)
    caminho_arquivo = tmp_path / "dados.txt"
    processador.salvar_dados(caminho_arquivo)
    
    with open(caminho_arquivo, 'r') as arquivo:
        conteudo = arquivo.read().strip().split('\n')
    
    assert conteudo == dados