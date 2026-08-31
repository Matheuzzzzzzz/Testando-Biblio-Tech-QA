from src.bibliotech import pode_emprestar, calcular_multa, classificar_atraso

# Testes RF01 (Caixa Preta e Branca)
def test_usuario_valido_pode_emprestar():
    assert pode_emprestar(True, False, 0) is True

def test_usuario_inativo_nao_pode_emprestar():
    assert pode_emprestar(False, False, 0) is False

def test_usuario_com_pendencia_nao_pode_emprestar():
    assert pode_emprestar(True, True, 0) is False

def test_usuario_no_limite_nao_pode_emprestar():
    # Falha esperada revelando o defeito de lógica no valor de fronteira
    assert pode_emprestar(True, False, 3) is False

# Testes RF02
def test_multa_sem_atraso():
    assert calcular_multa(0) == 0.0

def test_multa_atraso_leve_limite():
    assert calcular_multa(7) == 14.0

def test_multa_atraso_excedente():
    assert calcular_multa(8) == 17.0

# Testes RF03
def test_classificacao_sem_atraso():
    assert classificar_atraso(0) == "sem atraso"

def test_classificacao_leve():
    assert classificar_atraso(5) == "atraso leve"

def test_classificacao_moderado():
    assert classificar_atraso(15) == "atraso moderado"

def test_classificacao_grave():
    assert classificar_atraso(35) == "atraso grave"
