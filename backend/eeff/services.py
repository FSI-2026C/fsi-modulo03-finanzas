"""Reglas de dominio del ciclo de vida de los Estados Financieros (Módulo III).

Ciclo permitido: BORRADOR -> VALIDADO -> APROBADO. Un EEFF APROBADO es inmutable.
"""
from decimal import Decimal

TRANSICIONES_PERMITIDAS = {
    "BORRADOR": "VALIDADO",
    "VALIDADO": "APROBADO",
}


class TransicionInvalidaError(Exception):
    """Se intentó un cambio de estado no permitido por el ciclo de vida."""


def verificar_ecuacion_contable(total_activo: Decimal, total_pasivo: Decimal, total_patrimonio: Decimal) -> dict:
    """Comprueba Activo = Pasivo + Patrimonio con precisión de 2 decimales."""
    pasivo_mas_patrimonio = (total_pasivo + total_patrimonio).quantize(Decimal("0.01"))
    activo = total_activo.quantize(Decimal("0.01"))
    diferencia = activo - pasivo_mas_patrimonio
    return {
        "total_activo": activo,
        "total_pasivo_mas_patrimonio": pasivo_mas_patrimonio,
        "diferencia": diferencia,
        "cuadrado": diferencia == Decimal("0.00"),
    }


def siguiente_estado(estado_actual: str) -> str:
    """Devuelve el siguiente estado válido o lanza TransicionInvalidaError."""
    if estado_actual not in TRANSICIONES_PERMITIDAS:
        raise TransicionInvalidaError(
            f"El estado '{estado_actual}' no admite transiciones (documento cerrado o desconocido)."
        )
    return TRANSICIONES_PERMITIDAS[estado_actual]


def avanzar_estado(eeff: dict, estado_destino: str) -> dict:
    """Aplica la transición solicitada validando el ciclo de vida y la ecuación contable.

    Devuelve una copia del EEFF con el estado actualizado; no modifica el original.
    """
    esperado = siguiente_estado(eeff["estado"])
    if estado_destino != esperado:
        raise TransicionInvalidaError(
            f"Transición no permitida: {eeff['estado']} -> {estado_destino}. Se esperaba {esperado}."
        )

    if eeff["tipo_eeff"] == "BALANCE_GENERAL":
        resumen = verificar_ecuacion_contable(
            eeff["total_activo"], eeff["total_pasivo"], eeff["total_patrimonio"]
        )
        if not resumen["cuadrado"]:
            raise TransicionInvalidaError(
                f"La ecuación contable no cuadra (diferencia {resumen['diferencia']} PEN)."
            )

    actualizado = dict(eeff)
    actualizado["estado"] = estado_destino
    actualizado["habilitado_ple"] = estado_destino in ("VALIDADO", "APROBADO")
    return actualizado
