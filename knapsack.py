def knapsack(capacity, weights, values):
    """
    Решает задачу о рюкзаке с помощью динамического программирования.

    :param capacity: Вместимость рюкзака.
    :param weights: Список весов предметов.
    :param values: Список стоимостей предметов.
    :return: Максимальная стоимость, которую можно унести.
    """
    n = len(weights)
    # Создаем таблицу dp размером (n+1) x (capacity+1)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    # Заполняем таблицу
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            # Вес текущего предмета
            weight_i = weights[i - 1]
            # Стоимость текущего предмета
            value_i = values[i - 1]

            # Если вес текущего предмета больше текущей вместимости w,
            # то мы не можем его положить, берем значение из строки выше
            if weight_i > w:
                dp[i][w] = dp[i - 1][w]
            else:
                # Иначе выбираем максимум между:
                # - стоимостью без текущего предмета (dp[i-1][w])
                # - стоимостью текущего предмета + стоимость для оставшейся вместимости (dp[i-1][w-weight_i])
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weight_i] + value_i)

    # Максимальная стоимость находится в правом нижнем углу таблицы
    return dp[n][capacity]

# Пример использования
if __name__ == "__main__":
    values = [60, 100, 120]
    weights = [10, 20, 30]
    capacity = 50
    max_value = knapsack(capacity, weights, values)
    print(f"Максимальная стоимость для рюкзака вместимостью {capacity}: {max_value}")