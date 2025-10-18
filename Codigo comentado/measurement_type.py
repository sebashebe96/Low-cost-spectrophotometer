# -*- coding: utf-8 -*-
"""
Define constantes y enumeraciones (Enum) para representar los diferentes
estados y modos de la aplicación, mejorando la legibilidad y previniendo
errores de tipeo.
"""
from enum import Enum, auto

class MeasurementType:
    """Define los tipos de medición que puede realizar el espectrofotómetro."""
    CONTINUOUS = "Continuo"
    SINGLE_AVERAGED = "Único (Promediado)"
    SEQUENTIAL = "Secuencial (Automático)"

class PlotType(Enum):
    """Define los tipos de gráficos que se pueden visualizar."""
    INTENSITY = auto()
    ABSORBANCE = auto()
    TRANSMITTANCE = auto()

class AppState(Enum):
    """Define los estados operativos principales de la aplicación."""
    IDLE = auto()
    MEASURING_MAIN = auto()
    MEASURING_DIRECT = auto()
    CLOSING = auto()