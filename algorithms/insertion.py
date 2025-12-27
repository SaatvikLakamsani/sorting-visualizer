def insertion_sort(arr):
    a = arr.copy()
    steps = [a.copy()]
    swaps = 0
    comparisons = 0

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if a[j] > key:
                a[j + 1] = a[j]
                swaps += 1
                j -= 1
                steps.append(a.copy())
            else:
                break

        a[j + 1] = key
        steps.append(a.copy())

    return steps, swaps, comparisons
