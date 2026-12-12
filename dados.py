"""Dados do enunciado: Contratação de Energia de uma Distribuidora."""

ANOS = [0, 1, 2, 3, 4, 5]
VR = 100.0  # Valor de Referência (R$/MWh), constante
HORAS_ANO = 8760  # 1 MWm durante um ano = 8.760 MWh

# Demanda histórica (MWm), usada no limite de repasse do A-3
DEMANDA_HISTORICA = {-2: 99.0, -1: 97.0, 0: 100.0}

# Tabela 1 – Contratos remanescentes: volume total (MWm) e preço médio (R$/MWh)
REMANESCENTES = {
    0: {"volume": 100, "preco": 102},
    1: {"volume": 80,  "preco": 112},
    2: {"volume": 75,  "preco": 98},
    3: {"volume": 45,  "preco": 107},
    4: {"volume": 30,  "preco": 89},
    5: {"volume": 15,  "preco": 91},
}

# Tabela 2 – Regras dos leilões
# atraso = anos entre o leilão e o início da entrega; duracao = anos de entrega
LEILOES = {
    "A-0": {"atraso": 0, "duracao": 2},   # repasse limitado ao VR
    "A-1": {"atraso": 1, "duracao": 4},   # repasse total
    "A-3": {"atraso": 3, "duracao": 15},  # total até 2% da demanda de 2 anos antes; acima disso, até o VR
    "A-5": {"atraso": 5, "duracao": 30},  # repasse total
}

# Tabela 3 – Preço de cada leilão por ano em que ele acontece (R$/MWh)
PRECOS_LEILAO = {
    "A-0": [113.00, 98.00, 103.00, 89.00, 104.00, 104.00],
    "A-1": [107.00, 99.00, 103.00, 105.00, 54.00],
    "A-3": [98.00, 103.00, 55.00],
    "A-5": [74.00],
}

# Tabelas 4, 5 e 6 – Volumes comprados (MWm) por leilão, no ano do leilão
ESTRATEGIAS = {
    "Estratégia 1": {
        "A-0": [0, 6, 10, 3, 1.12, 0],
        "A-1": [20, 5, 30, 15, 15],
        "A-3": [2, 5, 9],
        "A-5": [18],
    },
    "Estratégia 2": {
        "A-0": [1, 7, 12, 3, 15, 5],
        "A-1": [19, 5, 21, 10, 10],
        "A-3": [14, 4, 8],
        "A-5": [10],
    },
    "Estratégia 3": {
        "A-0": [0, 6, 5, 3, 5, 5],
        "A-1": [16, 12, 21, 9, 10],
        "A-3": [25, 5, 6],
        "A-5": [13],
    },
}

# Tabelas 7 e 8 – Cenários determinísticos
CENARIOS = {
    "Cenário 1": {
        "demanda": [100.00, 102.78, 105.64, 108.53, 111.67, 114.71],
        "pld":     [135.00, 102.92, 97.70, 102.80, 103.68, 93.63],
    },
    "Cenário 2": {
        "demanda": [100.00, 101.53, 103.62, 105.65, 108.01, 110.67],
        "pld":     [135.00, 128.81, 78.90, 114.39, 105.00, 100.63],
    },
}

# Parâmetros do Monte Carlo (item 3)
PLD_MEDIA = 100.0
PLD_DESVIO = 33.0
CRESCIMENTO_DEMANDA = 1.028
RUIDO_DEMANDA = 1.5  # ruído uniforme entre -1,5 e +1,5
N_CENARIOS = 100