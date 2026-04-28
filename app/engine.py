def calcular_descuento(monto):
    if monto < 0:
        raise ValueError("El monto no puede ser negativo")
    
    if monto > 1000:
        return monto * 0.85  # Aplica 15% de descuento
    
    return monto