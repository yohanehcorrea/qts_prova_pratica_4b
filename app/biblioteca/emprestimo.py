LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00

FATOR_PAGAMENTO_PERFIL = {
    "aluno": 1.0,
    "funcionario": 0.80,
    "professor": 0.50
}

TETO_MAXIMO_MULTA = 60.0

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0
    elif dias_atraso <= LIMITE_ATRASO_LEVE:
        valor = dias_atraso * VALOR_DIARIA_LEVE
    else:
        valor = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    perfil = perfil_leitor.strip().lower()
    fator = FATOR_PAGAMENTO_PERFIL.get(perfil, 1.0)

    valor = valor * fator
    valor = min(valor, TETO_MAXIMO_MULTA)

    return round(valor, 2)
