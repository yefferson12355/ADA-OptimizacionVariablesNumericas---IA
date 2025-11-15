
def dfs_logica_iterativa(grafo, nodo_inicial):
    """
    Implementa la lógica de DFS usando una Pila (Stack) explícita.
    """
    # 1. Crear Pila y conjunto de visitados
    pila = []
    visitados = set()

    # 2. Meter (push) el nodo inicial
    pila.append(nodo_inicial)

    print(f"\nIniciando DFS (Iterativo) desde '{nodo_inicial}':")

    # 3. Mientras la Pila no esté vacía
    while pila:
        # 4. Sacar (pop) un nodo_actual de la CIMA
        nodo_actual = pila.pop()

        # 5. Si ya fue visitado, ignorar
        # (Esto es necesario porque podemos agregar un nodo a la pila 
        # varias veces antes de que sea visitado)
        if nodo_actual in visitados:
            continue

        # 6. Marcar como visitado
        visitados.add(nodo_actual)
        
        # 7. (Procesar el nodo)
        print(f"  Visitando: {nodo_actual}")

        # 8. Para cada vecino
        for vecino in grafo[nodo_actual]:
            # 9. Si no está visitado
            if vecino not in visitados:
                # 10. Meter (push) a la Pila
                pila.append(vecino)