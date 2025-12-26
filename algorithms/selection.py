def selection_sort(arr):
    a = arr.copy()
    n = len(a)

    steps = []
    comparisons = 0
    swaps = 0

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if a[j] < a[min_idx]:
                min_idx = j

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
            steps.append(a.copy())
            
    return {
        "sorted_array": a,
        "steps": steps,
        "comparisons": comparisons,
        "swaps": swaps
    }
