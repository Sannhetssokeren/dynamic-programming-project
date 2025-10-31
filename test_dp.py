from knapsack import knapsack
from lcs import lcs_length
from partition_count import count_partitions
from floyd_warshall import floyd_warshall

def test_all():
    print("--- Тестирование всех компонентов динамического программирования ---")

    # 1. Задача о рюкзаке
    print("\n1. Тестирование задачи о рюкзаке:")
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    max_value = knapsack(capacity, weights, values)
    print(f"  Веса: {weights}, Стоимости: {values}, Вместимость: {capacity}")
    print(f"  Максимальная стоимость: {max_value}")

    # 2. LCS
    print("\n2. Тестирование LCS:")
    s1 = "ABCDGH"
    s2 = "AEDFHR"
    length = lcs_length(s1, s2)
    print(f"  Строка 1: '{s1}', Строка 2: '{s2}'")
    print(f"  Длина LCS: {length}")

    # 3. Количество разбиений
    print("\n3. Тестирование количества разбиений:")
    n = 4
    count = count_partitions(n)
    print(f"  Число: {n}")
    print(f"  Количество разбиений: {count}")

    # 4. Флойд-Уоршелл
    print("\n4. Тестирование Флойда-Уоршелла:")
    INF = float('inf')
    graph = [
        [0, 3, 6, INF],
        [INF, 0, 2, 1],
        [INF, INF, 0, 2],
        [INF, INF, INF, 0]
    ]
    print("  Матрица смежности:")
    for row in graph:
        print(f"    {row}")

    shortest_paths = floyd_warshall(graph)
    print("  Матрица кратчайших расстояний:")
    for row in shortest_paths:
        print(f"    {row}")

    print("\n--- Тестирование всех компонентов завершено ---")

if __name__ == "__main__":
    test_all()