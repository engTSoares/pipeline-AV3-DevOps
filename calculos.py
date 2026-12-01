"""Funções de cálculo usadas no projeto: IMC e consumo diário de água."""


def _validar_positivo(valor, nome):
    """Garante que o valor é um número maior que zero."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise ValueError(f"{nome} deve ser um número")
    if valor <= 0:
        raise ValueError(f"{nome} deve ser maior que zero")


def calcular_imc(peso_kg, altura_m):
    """Recebe peso (kg) e altura (m) e devolve o IMC com 2 casas decimais."""
    _validar_positivo(peso_kg, "peso")
    _validar_positivo(altura_m, "altura")
    return round(peso_kg / (altura_m ** 2), 2)


def calcular_consumo_agua(peso_kg):
    """Recebe o peso (kg) e devolve o consumo diário de água em litros (35 mL por kg)."""
    _validar_positivo(peso_kg, "peso")
    return round(peso_kg * 30 / 1000, 2)
