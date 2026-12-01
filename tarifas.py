# Cálculo proporcional de tarifas según segmentos recorridos
from config import TOTAL_SEGMENTOS


def calcular_tarifa(tarifa_base: int, pos_origen: int, pos_destino: int) -> int:
    usados: int = abs(pos_destino - pos_origen)
    no_usados: int = TOTAL_SEGMENTOS - usados
    return tarifa_base * (10 - no_usados) // 10
