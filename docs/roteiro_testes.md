# Caso de Teste 01 ao 04 (Exemplo Consolidado - RF01)
ID: CT-01 ao CT-04
Requisito: RF01
Título: Validação de regras de empréstimo (Atividade, Pendência e Limite)
Tipo: Caixa preta / Caixa Branca
Prioridade: Alta
Pré-condição: Sistema disponível.

Passos e Resultados Esperados:
1. Executar pode_emprestar(True, False, 0) -> Esperado: True
2. Executar pode_emprestar(False, False, 0) -> Esperado: False
3. Executar pode_emprestar(True, True, 0) -> Esperado: False
4. Executar pode_emprestar(True, False, 3) -> Esperado: False

Status CT-04 (Valor de Fronteira): [x] Falhou (Defeito encontrado)
