def bubble_sort(arr):
    a = arr.copy()
    steps = [a.copy()]
    swaps = 0
    comparisons = 0

    n = len(a)
    for i in range(n):
        for j in range(n - i - 1):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                steps.append(a.copy())

    return steps, swaps, comparisons
