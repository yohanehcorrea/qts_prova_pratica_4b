# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================



import pytest
from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize("dias_atraso, resultado_esperado", [
    (0, 0.0),
    (-2, 0.0),
    (1, 1.5),
    (4, 6.0),
    (7, 10.5),
    (8, 29.0),
    (10, 35.0),
])
def test_calcular_multa_atraso(dias_atraso, resultado_esperado):
    assert calcular_multa_atraso(dias_atraso) == resultado_esperado


@pytest.mark.parametrize("perfil_leitor, dias_atraso, resultado_esperado", [
    ("aluno", 10, 35.0),
    ("professor", 10, 17.5),
    ("funcionario", 10, 28.0),
    (" Professor ", 10, 17.5),
    ("PROFESSOR", 10, 17.5),
])
def test_calcular_multa_por_perfil(
    perfil_leitor, dias_atraso, resultado_esperado
):
    assert calcular_multa_atraso(
        dias_atraso, perfil_leitor
    ) == resultado_esperado


def test_limite_maximo_multa():
    assert calcular_multa_atraso(25, "aluno") == 60.0
