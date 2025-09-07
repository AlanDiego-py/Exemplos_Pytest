from src.soma import soma
# importando a função soma do arquivo soma.py

def test_soma():    
    assert soma(2, 3) == 5
    assert soma(-1, 1) == 0
    assert soma(0, 0) == 0
    assert soma(-2, -3) == -5
