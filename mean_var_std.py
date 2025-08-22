import numpy as np

def calculate(list_input):
    
    # Verificar se a lista tem exatamente 9 elementos
    if len(list_input) != 9:
        raise ValueError("A lista deve conter nove números")
    
    # Converter a lista em uma matriz numpy 3x3
    matrix = np.array(list_input).reshape(3, 3)
    
    # Calcular estatísticas
    calculations = {
        'mean': [
            matrix.mean(axis=0).tolist(),  # média das colunas (axis=0)
            matrix.mean(axis=1).tolist(),  # média das linhas (axis=1)
            matrix.mean().tolist()         # média de todos os elementos
        ],
        'variance': [
            matrix.var(axis=0).tolist(),   # variância das colunas
            matrix.var(axis=1).tolist(),   # variância das linhas
            matrix.var().tolist()          # variância de todos os elementos
        ],
        'standard deviation': [
            matrix.std(axis=0).tolist(),   # desvio padrão das colunas
            matrix.std(axis=1).tolist(),   # desvio padrão das linhas
            matrix.std().tolist()          # desvio padrão de todos os elementos
        ],
        'max': [
            matrix.max(axis=0).tolist(),   # máximo das colunas
            matrix.max(axis=1).tolist(),   # máximo das linhas
            matrix.max().tolist()          # máximo de todos os elementos
        ],
        'min': [
            matrix.min(axis=0).tolist(),   # mínimo das colunas
            matrix.min(axis=1).tolist(),   # mínimo das linhas
            matrix.min().tolist()          # mínimo de todos os elementos
        ],
        'sum': [
            matrix.sum(axis=0).tolist(),   # soma das colunas
            matrix.sum(axis=1).tolist(),   # soma das linhas
            matrix.sum().tolist()          # soma de todos os elementos
        ]
    }
    
    return calculations
