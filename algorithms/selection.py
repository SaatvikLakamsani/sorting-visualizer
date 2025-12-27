def selection_sort(arr):
    a = arr.copy()
    steps = [a.copy()]
    swaps = 0
    comparisons = 0

    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j

        # count swap even if i == min_idx
        a[i], a[min_idx] = a[min_idx], a[i]
        swaps += 1
        steps.append(a.copy())

    return steps, swaps, comparisons
