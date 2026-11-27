def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
  if dias_atraso <= 0:
    return 0.0
  elif dias_atraso <= 7:
    return dias_atraso * 1.50
  else:
    return (dias_atraso * 3.00) + 5.00