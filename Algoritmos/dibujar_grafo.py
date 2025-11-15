import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import os
import numpy as np

def crear_grafo_completo_desde_matriz(ruta_matriz):
    """
    Crea un grafo COMPLETO a partir de una matriz de correlación CSV.
    Incluye TODAS las correlaciones, sin filtros.
    """
    # Cargar matriz de correlación
    matriz = pd.read_csv(ruta_matriz, index_col=0)
    variables = matriz.columns.tolist()
    
    # Crear grafo vacío
    G = nx.Graph()
    G.add_nodes_from(variables)
    
    # Añadir TODAS las aristas (excepto diagonal)
    for i in range(len(variables)):
        for j in range(i + 1, len(variables)):
            var1 = variables[i]
            var2 = variables[j]
            correlacion = matriz.loc[var1, var2]
            
            G.add_edge(var1, var2, 
                      weight=correlacion, 
                      abs_weight=abs(correlacion))
    
    print(f"  ✅ Nodos: {len(G.nodes())} | Aristas: {len(G.edges())}")
    return G

def dibujar_grafo_completo(G, titulo="Grafo Completo de Correlaciones"):
    """
    Dibuja el grafo COMPLETO con todas las correlaciones.
    """
    plt.figure(figsize=(16, 12))
    
    # Calcular posiciones con algoritmo de fuerzas dirigidas
    pos = nx.spring_layout(G, k=2, iterations=100, weight='abs_weight')
    
    # Preparar colores y tamaños de nodos
    colores_nodos = []
    tamanos_nodos = []
    
    for nodo in G.nodes():
        if nodo == 'target_y':
            colores_nodos.append('red')
            tamanos_nodos.append(1000)
        elif 'x_' in nodo:
            colores_nodos.append('lightblue')
            tamanos_nodos.append(600)
        else:
            colores_nodos.append('gray')
            tamanos_nodos.append(400)
    
    # Preparar colores y grosores de aristas
    colores_aristas = []
    grosores_aristas = []
    
    for u, v in G.edges():
        correlacion = G[u][v]['weight']
        abs_corr = G[u][v]['abs_weight']
        
        if correlacion > 0:
            colores_aristas.append('green')
        else:
            colores_aristas.append('red')
            
        grosores_aristas.append(abs_corr * 2)
    
    # Dibujar el grafo COMPLETO
    nx.draw_networkx_nodes(G, pos, 
                          node_color=colores_nodos,
                          node_size=tamanos_nodos,
                          alpha=0.9)
    
    nx.draw_networkx_edges(G, pos,
                          width=grosores_aristas,
                          edge_color=colores_aristas,
                          alpha=0.4)
    
    nx.draw_networkx_labels(G, pos, 
                           font_size=8,
                           font_weight='bold')
    
    # Configurar el gráfico
    plt.title(titulo, fontsize=16, fontweight='bold', pad=20)
    plt.axis('off')
    
    # Leyenda
    leyenda_texto = (
        "🔴 target_y  |  🔵 Variables x  |  🟢 Correlación +  |  🔴 Correlación -\n"
        f"Nodos: {len(G.nodes())} | Aristas: {len(G.edges())}"
    )
    
    plt.figtext(0.02, 0.02, leyenda_texto,
               fontsize=10, 
               bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.9))
    
    plt.tight_layout()
    plt.show()

def procesar_todas_particiones():
    """
    Procesa TODAS las particiones principales y crea grafos completos.
    """
    # Configuración de carpetas
    CARPETA_CORRELACION = "resultados_correlacion"
    CARPETA_GRAFOS = "resultados_grafos"
    
    os.makedirs(CARPETA_GRAFOS, exist_ok=True)
    
    # Lista de todas las particiones principales
    niveles = [2, 4, 8, 16]
    particiones = []
    
    for nivel in niveles:
        particiones.extend([f'B{nivel}C', f'W{nivel}C'])
    
    print(f"🎨 PROCESANDO {len(particiones)} PARTICIONES:")
    print("=" * 50)
    
    grafos = {}
    
    for particion in particiones:
        ruta_matriz = os.path.join(CARPETA_CORRELACION, f"{particion}_correlacion.csv")
        
        if os.path.exists(ruta_matriz):
            print(f"\n📊 {particion}:")
            
            # Crear grafo completo
            G = crear_grafo_completo_desde_matriz(ruta_matriz)
            
            # Dibujar grafo
            dibujar_grafo_completo(G, f"Grafo Completo: {particion}")
            
            # Guardar grafo para uso futuro
            grafos[particion] = G
            
            # Guardar estadísticas
            estadisticas = {
                'nodos': G.number_of_nodes(),
                'aristas': G.number_of_edges(),
                'densidad': nx.density(G),
                'correlacion_promedio': np.mean([G[u][v]['abs_weight'] for u, v in G.edges()])
            }
            
            print(f"  📈 Densidad: {estadisticas['densidad']:.4f}")
            print(f"  📈 Correlación promedio: {estadisticas['correlacion_promedio']:.4f}")
            
        else:
            print(f"⚠️  No encontrado: {ruta_matriz}")
    
    print("\n" + "=" * 50)
    print(f"✅ PROCESO COMPLETADO: {len(grafos)} grafos generados")
    
    return grafos

def mostrar_resumen_estadisticas(grafos):
    """
    Muestra un resumen estadístico de todos los grafos generados.
    """
    print(f"\n📊 RESUMEN ESTADÍSTICO DE TODOS LOS GRAFOS:")
    print("=" * 60)
    print(f"{'Partición':<10} {'Nodos':<8} {'Aristas':<8} {'Densidad':<12} {'Corr. Prom':<12}")
    print("-" * 60)
    
    for nombre, grafo in grafos.items():
        densidad = nx.density(grafo)
        corr_prom = np.mean([grafo[u][v]['abs_weight'] for u, v in grafo.edges()])
        
        print(f"{nombre:<10} {grafo.number_of_nodes():<8} {grafo.number_of_edges():<8} {densidad:<12.4f} {corr_prom:<12.4f}")

# EJECUCIÓN PRINCIPAL
if __name__ == "__main__":
    print("🚀 INICIANDO GENERACIÓN DE GRAFOS COMPLETOS")
    print("🎯 Objetivo: Crear grafos de correlación para TODAS las particiones")
    print("=" * 60)
    
    # Procesar TODAS las particiones
    todos_los_grafos = procesar_todas_particiones()
    
    # Mostrar resumen estadístico
    mostrar_resumen_estadisticas(todos_los_grafos)
    
    print(f"\n🎉 ¡PROCESO TERMINADO EXITOSAMENTE!")
    print(f"📁 Grafos generados: {len(todos_los_grafos)}")
    print(f"🔮 Próximo paso: Aplicar MST (Kruskal/Prim) a estos grafos")