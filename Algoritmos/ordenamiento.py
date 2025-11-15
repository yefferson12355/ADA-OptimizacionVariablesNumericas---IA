# Algoritmos de ordenamiento#

def bubble_sort(arr):
    """USO: Educativo, datasets pequeños < 100 elementos"""
    a = arr.copy()
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a


def insertion_sort(arr):
    """USO: Listas pequeñas o casi ordenadas"""
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def selection_sort(arr):
    """USO: Cuando el intercambio es costoso"""
    a = arr.copy()
    for i in range(len(a)):
        min_idx = i
        for j in range(i+1, len(a)):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a


def merge_sort(arr):
    """USO: Datasets grandes, necesita estabilidad"""
    def merge_sort_helper(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = merge_sort_helper(a[:mid])
        right = merge_sort_helper(a[mid:])
        return merge(left, right)
    
    def merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    return merge_sort_helper(arr.copy())


def quick_sort(arr):
    """USO: Datasets grandes, promedio más rápido"""
    if len(arr) <= 1:
        return arr.copy()
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x > pivot] # elementos mayores primero
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x < pivot]
    
    return quick_sort(left) + middle + quick_sort(right)


def heap_sort(arr):
    """USO: Cuando necesitas O(n log n) garantizado"""
    a = arr.copy()
    n = len(a)
    
    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        
        if l < n and a[l] > a[largest]:
            largest = l
        if r < n and a[r] > a[largest]:
            largest = r
        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            heapify(n, largest)
    
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    
    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]
        heapify(i, 0)
    
    return a


def shell_sort(arr):
    """USO: Datos medianos, mejora insertion sort"""
    a = arr.copy()
    gap = len(a) // 2
    
    while gap > 0:
        for i in range(gap, len(a)):
            temp = a[i]
            j = i
            while j >= gap and a[j - gap] > temp:
                a[j] = a[j - gap]
                j -= gap
            a[j] = temp
        gap //= 2
    
    return a


def counting_sort(arr):
    """USO: Valores en rango conocido pequeño"""
    if not arr:
        return arr.copy()
    
    a = arr.copy()
    max_val = max(a)
    min_val = min(a)
    
    count = [0] * (max_val - min_val + 1)
    
    for num in a:
        count[num - min_val] += 1
    
    result = []
    for idx, cnt in enumerate(count):
        result.extend([idx + min_val] * cnt)
    
    return result


def radix_sort(arr):
    """USO: Números enteros con dígitos similares"""
    if not arr:
        return arr.copy()
    
    a = arr.copy()
    max_num = max(a)
    exp = 1
    
    while max_num // exp > 0:
        a = counting_sort_radix(a, exp)
        exp *= 10
    
    return a


def counting_sort_radix(arr, exp):
    n = len(arr)
    output = [0] * n
    count = [0] * 10
    
    for i in range(n):
        index = (arr[i] // exp) % 10
        count[index] += 1
    
    for i in range(1, 10):
        count[i] += count[i - 1]
    
    i = n - 1
    while i >= 0:
        index = (arr[i] // exp) % 10
        output[count[index] - 1] = arr[i]
        count[index] -= 1
        i -= 1
    
    return output


def tim_sort(arr):
    """USO: Propósito general, mezcla merge + insertion"""
    a = arr.copy()
    min_run = 32
    n = len(a)
    
    for start in range(0, n, min_run):
        end = min(start + min_run - 1, n - 1)
        insertion_sort_tim(a, start, end)
    
    size = min_run
    while size < n:
        for start in range(0, n, size * 2):
            mid = min(n - 1, start + size - 1)
            end = min(n - 1, start + size * 2 - 1)
            if mid < end:
                merge_tim(a, start, mid, end)
        size *= 2
    
    return a


def insertion_sort_tim(arr, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def merge_tim(arr, left, mid, right):
    left_arr = arr[left:mid + 1]
    right_arr = arr[mid + 1:right + 1]
    
    i = j = 0
    k = left
    
    while i < len(left_arr) and j < len(right_arr):
        if left_arr[i] <= right_arr[j]:
            arr[k] = left_arr[i]
            i += 1
        else:
            arr[k] = right_arr[j]
            j += 1
        k += 1
    
    while i < len(left_arr):
        arr[k] = left_arr[i]
        i += 1
        k += 1
    
    while j < len(right_arr):
        arr[k] = right_arr[j]
        j += 1
        k += 1