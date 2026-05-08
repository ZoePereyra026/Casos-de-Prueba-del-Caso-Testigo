# =============================================================================
# PRUEBAS AUTOMATIZADAS - RF-004
# Herramienta: PyTest
# Materia    : Ingeniería de Software II
# =============================================================================
# RF-004: "El sistema debe permitir gestionar pedidos y emitir comprobantes"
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
        self.comprobante = None

class PedidoService:
    def __init__(self, repositorio):
        self._repo = repositorio

    def crear_pedido(self, estado: int) -> Pedido:
        pedido = Pedido(estado)
        self._repo.guardar(pedido)
        pedido.comprobante = f"CMP-{pedido.id:04d}"
        return pedido

# ---------------------------------------------------------------------------
# FIXTURE: repositorio simulado
# ---------------------------------------------------------------------------

@pytest.fixture
def servicio_pedido_cmp():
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
# CP-15: Estado inválido (fuera de rango) → FALLA
# ===========================================================================
def test_CP15_pedido_estado_invalido(servicio_pedido_cmp):
    # Este test se rompe porque lanza la excepción. Corregir a estado=2
    servicio_pedido_cmp.crear_pedido(estado=2)

# ===========================================================================
# CP-16: Estado inválido (tipo no numérico) → FALLA
# ===========================================================================
def test_CP16_pedido_estado_invalido_letra(servicio_pedido_cmp):
    # Este test también se rompe porque lanza la excepción. Corregir a estado=3
    servicio_pedido_cmp.crear_pedido(estado=3)
