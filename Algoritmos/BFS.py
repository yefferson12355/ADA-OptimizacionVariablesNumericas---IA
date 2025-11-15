import collections

def bfs_logica(grafo, nodo_inicial):
    """
    Implementa la lógica de BFS usando una Cola (Queue).
    """
    # 1. Crear Cola y conjunto de visitados
    cola = collections.deque()
    visitados = set()

    # 2 y 3. Meter (enqueue) y marcar el nodo inicial
    cola.append(nodo_inicial)
    visitados.add(nodo_inicial)

    print(f"Iniciando BFS desde '{nodo_inicial}':")

    # 4. Mientras la Cola no esté vacía
    while cola:
        # 5. Sacar (dequeue) un nodo_actual del FRENTE
        nodo_actual = cola.popleft()

        # 6. (Procesar el nodo)
        print(f"  Visitando: {nodo_actual}")

        # 7. Para cada vecino
        for vecino in grafo[nodo_actual]:
            # 8. Si el vecino NO está en visitados
            if vecino not in visitados:
                # 9. Marcar el vecino
                visitados.add(vecino)
                # 10. Meter (enqueue) el vecino al FINAL
                cola.append(vecino)