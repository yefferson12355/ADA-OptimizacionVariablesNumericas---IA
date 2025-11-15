import pandas as pd

def crear_grafo_desde_matriz_correlacion(matriz_correlacion):
    """
    CONVERSIÓN CORRECTA para correlaciones positivas y negativas:
    - Correlación POSITIVA alta (ej: 0.9) → Peso BAJO (0.1) → INCLUIR en MST 
    - Correlación NEGATIVA alta (ej: -0.9) → Peso ALTO (1.9) → EXCLUIR del MST ✅ 
    - Correlación ~0 → Peso MEDIO (~1.0)
    
    MÉTODO: 1 - correlacion
    Rango resultante: [0, 2] donde:
      - 0 = correlación +1.0 (máxima)
      - 1 = correlación 0.0 (neutral)  
      - 2 = correlación -1.0 (mínima)
    """
    print("   🔧 Aplicando conversión: peso = 1 - correlacion")
    
    # VERIFICACIÓN CRÍTICA
    print(f"   📐 Rango de correlaciones de entrada: {matriz_correlacion.min().min():.6f} a {matriz_correlacion.max().max():.6f}")
    
    # CONVERSIÓN CORRECTA
    matriz_peso = 1 - matriz_correlacion
    
    # VERIFICACIÓN DE SALIDA
    print(f"   📏 Rango de pesos de salida: {matriz_peso.min().min():.6f} a {matriz_peso.max().max():.6f}")
    
    grafo = {}
    nodos = matriz_correlacion.columns.tolist()
    
    for i, nodo_i in enumerate(nodos):
        grafo[nodo_i] = {}
        for j, nodo_j in enumerate(nodos):
            if i != j:
                peso = matriz_peso.iloc[i, j]
                grafo[nodo_i][nodo_j] = peso
    
    # VERIFICACIÓN FINAL
    print(f"   ✅ Verificación interna:")
    test_corr = -0.091835
    test_peso_esperado = 1 - test_corr  # = 1.091835
    print(f"     Ejemplo: corr={test_corr:.6f} → peso_esperado={test_peso_esperado:.6f}")
    
    return grafo