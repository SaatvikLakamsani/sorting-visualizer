def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    steps = []
    comparisons = 0
    swaps = 0
    for i in range(n):
        for j in range(0, n - i - 1):
            comparisons += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                steps.append(a.copy())
    return {
        "sorted_array": a,
        "steps": steps,
        "comparisons": comparisons,
        "swaps": swaps
    }
