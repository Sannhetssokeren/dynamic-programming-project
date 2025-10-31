def floyd_warshall(graph_matrix):
    """
    Находит кратчайшие пути между всеми парами вершин в графе (матрица смежности)
    с помощью алгоритма Флойда-Уоршелла.

    :param graph_matrix: Матрица смежности графа. graph_matrix[i][j] - вес ребра из i в j.
                         Если ребра нет, значение должно быть float('inf').
                         На диагонали должны быть 0.
    :return: Матрица кратчайших расстояний между всеми парами вершин.
    """
    n = len(graph_matrix)
    # Создаем копию матрицы, чтобы не изменять оригинальную
    dist = [row[:] for row in graph_matrix]

    # Основной цикл алгоритма
    # k - промежуточная вершина
    for k in range(n):
        # i - начальная вершина
        for i in range(n):
            # j - конечная вершина
            for j in range(n):
                # Проверяем, можно ли улучшить путь из i в j через k
                if dist[i][k] != float('inf') and dist[k][j] != float('inf'):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist

# Пример использования
if __name__ == "__main__":
    # Граф: 0 -> 1 (вес 3), 0 -> 2 (вес 6), 1 -> 2 (вес 2), 1 -> 3 (вес 1), 2 -> 3 (вес 2)
    # Вершины: 0, 1, 2, 3
    INF = float('inf')
    graph = [
        [0, 3, 6, INF],
        [INF, 0, 2, 1],
        [INF, INF, 0, 2],
        [INF, INF, INF, 0]
    ]

    print("Матрица смежности:")
    for row in graph:
        print(row)

    shortest_paths = floyd_warshall(graph)

    print("\nМатрица кратчайших расстояний:")
    for row in shortest_paths:
        print(row)