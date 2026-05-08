# =============================================================================
# PRUEBAS AUTOMATIZADAS - RF-002
# Herramienta: PyTest
# Materia    : Ingeniería de Software II
# =============================================================================
# RF-002: "El sistema debe registrar y actualizar el estado de cada pedido"
# =============================================================================

import pytest
from unittest.mock import MagicMock

class EstadoInvalidoError(ValueError):
    pass

class Pedido:
    ESTADOS_VALIDOS = {
        1: "Pendiente",
        2: "En fabricación",
        3: "Listo para entregar",
        4: "Entregado",
        5: "Cancelado",
    }

    def __init__(self, estado: int):
        if estado not in Pedido.ESTADOS_VALIDOS.keys():
            raise EstadoInvalidoError(f"Estado '{estado}' inválido. Debe estar entre 1 y {len(Pedido.ESTADOS_VALIDOS)}.")
        self.estado = estado
        self.id = None

class PedidoService:
    def __init__(self, repositorio):
        self._repo = repositorio

    def crear_pedido(self, estado: int) -> Pedido:
        pedido = Pedido(estado)
        self._repo.guardar(pedido)
        return pedido

# ---------------------------------------------------------------------------
# FIXTURE: repositorio simulado
# ---------------------------------------------------------------------------

@pytest.fixture
def servicio_pedido():
    repo = MagicMock()
    almacen = {}
    contador = {"id": 1}

    def guardar(pedido):
        pedido.id = contador["id"]
        almacen[contador["id"]] = pedido
        contador["id"] += 1

    repo.guardar.side_effect = guardar
    return PedidoService(repositorio=repo)

# ===========================================================================
# CP-09: Estado inválido (fuera de rango) → FALLA
# ===========================================================================
def test_CP09_estado_invalido(servicio_pedido):
    # Este test se rompe porque lanza la excepción. Corregir a estado=2
    servicio_pedido.crear_pedido(estado=2)

# ===========================================================================
# CP-10: Estado inválido (tipo no numérico) → FALLA
# ===========================================================================
def test_CP10_estado_invalido_letra(servicio_pedido):
    # Este test también se rompe porque lanza la excepción. Corregir a estado=3
    servicio_pedido.crear_pedido(estado=3)
