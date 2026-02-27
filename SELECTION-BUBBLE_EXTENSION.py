import random
import time
import matplotlib.pyplot as plt

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]

sizes = [500, 1000, 2000, 3000, 4000, 5000]
bubble_times = []
selection_times = []

for n in sizes:
    data = [random.randint(1, 10000) for _ in range(n)]

    arr1 = data.copy()
    start = time.time()
    bubble_sort(arr1)
    bubble_times.append(time.time() - start)

    arr2 = data.copy()
    start = time.time()
    selection_sort(arr2)
    selection_times.append(time.time() - start)

plt.plot(sizes, bubble_times, marker='o', label="Bubble Sort")
plt.plot(sizes, selection_times, marker='s', label="Selection Sort")

plt.xlabel("Number of Elements")
plt.ylabel("Execution Time (seconds)")
plt.title("Sorting Algorithm Performance Comparison")
plt.legend()
plt.grid(True)
plt.show()

