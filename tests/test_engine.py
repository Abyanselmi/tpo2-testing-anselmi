import pytest
from app.engine import calcular_descuento

# Caso 1: Exitoso (Compra > 1000 aplica 15% de descuento)
def test_descuento_exitoso():
    assert calcular_descuento(2000) == 1700

# Caso 2: Error (Monto negativo debe lanzar ValueError)
def test_monto_negativo_error():
    with pytest.raises(ValueError, match="El monto no puede ser negativo"):
        calcular_descuento(-50)

# Caso 3: Borde (Exactamente 1000 no aplica descuento)
def test_caso_borde_mil():
    assert calcular_descuento(1000) == 1000