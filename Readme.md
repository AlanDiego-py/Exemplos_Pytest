# Pytest Project

## Descrição
Este projeto é uma aplicação Python que utiliza o framework pytest para testes automatizados. O projeto contém módulos para realizar operações específicas e testes correspondentes para garantir a funcionalidade correta de cada módulo.

## Estrutura do Projeto
```
Pytest
├── src
│   ├── __init__.py
│   ├── Linear_regression.py
│   ├── Pipeline_dados.py
│   ├── soma.py
│   ├── Validação_modelo.py
│   └── __pycache__/
├── tests
│   ├── __init__.py
│   ├── test_prodados.py
│   ├── test_rg.py
│   ├── test_soma.py
│   ├── test_validaçao.py
│   └── __pycache__/
├── htmlcov
│   ├── .gitignore
│   ├── class_index.html
│   ├── coverage_html_cb_497bf287.js
│   ├── favicon_32_cb_58284776.png
│   ├── function_index.html
│   ├── index.html
│   ├── keybd_closed_cb_ce680311.png
│   ├── status.json
│   ├── style_cb_dca529e9.css
│   ├── z_145eef247bfb46b6___init___py.html
│   ├── z_145eef247bfb46b6_Linear_regression_py.html
│   ├── z_145eef247bfb46b6_Pipeline_dados_py.html
│   ├── z_145eef247bfb46b6_soma_py.html
│   ├── z_145eef247bfb46b6_Validação_modelo_py.html
├── pytest.ini
└── README.md
```

## Módulos
- **src/**
  - **Linear_regression.py**: Contém funções e classes para realizar regressão linear.
  - **Pipeline_dados.py**: Implementa um pipeline para processamento de dados.
  - **soma.py**: Implementa uma função para somar dois números.
  - **Validação_modelo.py**: Contém funções para validar modelos de machine learning.

- **tests/**
  - **test_prodados.py**: Testes para o módulo de processamento de dados.
  - **test_rg.py**: Testes para o módulo de regressão linear.
  - **test_soma.py**: Testes para a função de soma.
  - **test_validaçao.py**: Testes para a validação de modelos.

## Configuração do Pytest
O projeto utiliza o pytest para testes automatizados. A configuração do pytest está definida no arquivo `pytest.ini`, que inclui opções para relatórios de cobertura de código.

## Execução dos Testes
Para executar os testes, utilize o seguinte comando no terminal:
```
pytest
```

## Relatórios de Cobertura
Os relatórios de cobertura de código são gerados automaticamente e podem ser visualizados na pasta `htmlcov`. Abra o arquivo `index.html` no seu navegador para visualizar o relatório.

## Contribuição
Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## Licença
Este projeto está licenciado sob a MIT License. Veja o arquivo LICENSE para mais detalhes.