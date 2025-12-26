def insertion_sort(arr):
    a = arr.copy()

    steps = []
    comparisons = 0
    swaps = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            comparisons += 1
            a[j + 1] = a[j]
            swaps += 1
            j -= 1
            steps.append(a.copy())

        a[j + 1] = key
        steps.append(a.copy())

    return {
        "sorted_array": a,
        "steps": steps,
        "comparisons": comparisons,
        "swaps": swaps
    }
