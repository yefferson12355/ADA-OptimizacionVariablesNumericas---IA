# ================== ALGORITMO KRUSKAL ================== #

def kruskal_mst(grafo):
    """
    ALGORITMO DE KRUSKAL - Encuentra el Árbol de Expansión Mínima (MST)
    
    PASOS:
    1. Ordenar todas las aristas por peso (menor a mayor)
    2. Usar Union-Find para detectar ciclos
    3. Agregar aristas que no formen ciclos hasta tener V-1 aristas
    
    ENTRADA: grafo = {nodo: {vecino: peso, ...}, ...}
    SALIDA: (lista_aristas_mst, peso_total)
    """
    
    # 1. Recoger y ordenar todas las aristas por peso
    aristas = []
    for nodo in grafo:
        for vecino, peso in grafo[nodo].items():
            # Evitar duplicados (solo guardar una dirección)
            if nodo < vecino:
                aristas.append((peso, nodo, vecino))
    
    # Ordenar por peso (menor a mayor)
    aristas.sort()
    
    # 2. Estructuras para Union-Find
    padre = {}
    rango = {}
    
    # Inicializar cada nodo como su propio padre
    for nodo in grafo:
        padre[nodo] = nodo
        rango[nodo] = 0
    
    def encontrar(nodo):
        # Encontrar la raíz del conjunto con compresión de ruta
        if padre[nodo] != nodo:
            padre[nodo] = encontrar(padre[nodo])
        return padre[nodo]
    
    def unir(nodo1, nodo2):
        # Unir dos conjuntos usando unión por rango
        raiz1 = encontrar(nodo1)
        raiz2 = encontrar(nodo2)
        
        if raiz1 == raiz2:
            return False  # Ya están en el mismo conjunto (formarían ciclo)
        
        # Unión por rango para mantener el árbol balanceado
        if rango[raiz1] < rango[raiz2]:
            padre[raiz1] = raiz2
        elif rango[raiz1] > rango[raiz2]:
            padre[raiz2] = raiz1
        else:
            padre[raiz2] = raiz1
            rango[raiz1] += 1
        
        return True
    
    # 3. Algoritmo principal de Kruskal
    mst = []           # Lista de aristas del MST
    peso_total = 0     # Peso total del MST
    aristas_agregadas = 0
    
    for peso, u, v in aristas:
        # Si agregar esta arista no forma ciclo
        if unir(u, v):
            mst.append((u, v, peso))
            peso_total += peso
            aristas_agregadas += 1
            
            # Condición de parada: MST completo (V-1 aristas)
            if aristas_agregadas == len(grafo) - 1:
                break
    
    return mst, peso_total