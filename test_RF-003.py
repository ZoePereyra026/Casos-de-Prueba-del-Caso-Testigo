# =============================================================================
# PRUEBAS AUTOMATIZADAS - RF-003
# Herramienta: PyTest
# Materia    : Ingeniería de Software II
# =============================================================================
# RF-003: "El sistema debe registrar los muebles fabricados con tipo y cantidad"
# =============================================================================

import pytest
from unittest.mock import MagicMock

class CantidadInvalidaError(ValueError):
    pass

class TipoInvalidoError(ValueError):
    pass

class Mueble:
    TIPOS_VALIDOS = {
        1: "Mesa",
        2: "Silla",
        3: "Armario",
        4: "Banco",
    }

    def __init__(self, tipo: int, cantidad: int):
        if tipo not in Mueble.TIPOS_VALIDOS.keys():
            raise TipoInvalidoError(f"Tipo '{tipo}' no válido. Debe estar entre 1 y {len(Mueble.TIPOS_VALIDOS)}.")
        if cantidad is None or not isinstance(cantidad, int):
            raise CantidadInvalidaError("Cantidad inválida. Debe ser un número entero.")
        if cantidad <= 0:
            raise CantidadInvalidaError("Cantidad inválida. Debe ser mayor que cero.")
        self.tipo = tipo
        self.cantidad = cantidad
        self.id = None

class MuebleService:
    def __init__(self, repositorio):
        self._repo = repositorio

    def registrar_mueble(self, tipo: int, cantidad: int) -> Mueble:
        mueble = Mueble(tipo, cantidad)
        self._repo.guardar(mueble)
        return mueble

# ---------------------------------------------------------------------------
# FIXTURE: repositorio simulado
# ---------------------------------------------------------------------------

@pytest.fixture
def servicio_mueble():
    repo = MagicMock()
    almacen = {}
    contador = {"id": 1}

    def guardar(mueble):
        mueble.id = contador["id"]
        almacen[contador["id"]] = mueble
        contador["id"] += 1

    repo.guardar.side_effect = guardar
    return MuebleService(repositorio=repo)

# ===========================================================================
# CP-12: Cantidad inválida (negativa) → FALLA
# ===========================================================================
def test_CP12_mueble_cantidad_invalida(servicio_mueble):
    # Este test se rompe porque lanza la excepción. Corregir a cantidad=10
    servicio_mueble.registrar_mueble(tipo=2, cantidad=10)

# ===========================================================================
# CP-13: Tipo inválido → FALLA
# ===========================================================================
def test_CP13_mueble_tipo_invalido(servicio_mueble):
    # Este test también se rompe porque lanza la excepción. Corregir a tipo=2
    servicio_mueble.registrar_mueble(tipo=2, cantidad=5)