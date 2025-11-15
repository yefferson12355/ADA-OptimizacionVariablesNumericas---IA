# ================== ALGORITMO PRIM ================== #

def prim_mst(grafo, nodo_inicio=None):
    """
    ALGORITMO DE PRIM - Encuentra el Árbol de Expansión Mínima (MST)
    
    PASOS:
    1. Comenzar desde un nodo arbitrario
    2. Usar heap para expandir con la arista más barata
    3. Mantener conjunto de nodos visitados
    4. Crecer el MST agregando aristas mínimas a nuevos nodos
    
    ENTRADA: grafo = {nodo: {vecino: peso, ...}, ...}, nodo_inicio (opcional)
    SALIDA: (lista_aristas_mst, peso_total)
    """
    
    if not grafo:
        return [], 0
    
    # Si no se especifica inicio, tomar el primer nodo
    if nodo_inicio is None:
        nodo_inicio = next(iter(grafo))
    
    # Estructuras para el algoritmo
    visitado = set([nodo_inicio])  # Nodos ya en el MST
    mst = []                      # Aristas del MST
    peso_total = 0                # Peso total
    
    # Heap para mantener aristas disponibles (peso, nodo_origen, nodo_destino)
    from heapq import heappush, heappop
    heap_aristas = []
    
    # Inicializar heap con aristas del nodo inicial
    for vecino, peso in grafo[nodo_inicio].items():
        heappush(heap_aristas, (peso, nodo_inicio, vecino))
    
    # Algoritmo principal
    while heap_aristas and len(visitado) < len(grafo):
        # Tomar la arista más barata
        peso, u, v = heappop(heap_aristas)
        
        # Si el nodo destino ya está visitado, saltar
        if v in visitado:
            continue
        
        # Agregar arista al MST
        mst.append((u, v, peso))
        peso_total += peso
        visitado.add(v)
        
        # Agregar aristas del nuevo nodo al heap
        for vecino, peso_vec in grafo[v].items():
            if vecino not in visitado:
                heappush(heap_aristas, (peso_vec, v, vecino))
    
    return mst, peso_total