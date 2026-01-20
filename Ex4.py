def is_max_heap(arr, i=0, key=lambda x: x):
    def parent(idx):
        return (idx - 1) // 2
    for j in range(i + 1, len(arr)):
        if key(arr[parent(j)]) < key(arr[j]):
            return False
    return True

