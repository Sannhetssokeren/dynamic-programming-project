def lcs_length(str1, str2):
    """
    Находит длину наибольшей общей подпоследовательности (LCS) двух строк.

    :param str1: Первая строка.
    :param str2: Вторая строка.
    :return: Длина LCS.
    """
    m = len(str1)
    n = len(str2)

    # Создаем таблицу dp размером (m+1) x (n+1)
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    # Заполняем таблицу
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i - 1] == str2[j - 1]:
                # Если символы совпадают, добавляем 1 к значению из диагональной ячейки
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                # Иначе берем максимум из верхней и левой ячеек
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Длина LCS находится в правом нижнем углу таблицы
    return dp[m][n]

# Пример использования
if __name__ == "__main__":
    s1 = "ABCDGH"
    s2 = "AEDFHR"
    length = lcs_length(s1, s2)
    print(f"Длина LCS для '{s1}' и '{s2}': {length}")